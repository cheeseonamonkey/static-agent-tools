"""Read-only syntax graph and conservative cleanup candidates."""
import argparse
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path

LANG = {".js": "javascript", ".mjs": "javascript", ".cjs": "javascript",
        ".py": "python", ".cs": "csharp", ".nim": "nim"}
DEFS = {
    "function_declaration", "generator_function_declaration", "class_declaration",
    "method_definition", "function_definition", "class_definition",
    "struct_declaration", "interface_declaration", "record_declaration",
    "method_declaration", "constructor_declaration", "local_function_statement",
    "proc_declaration", "func_declaration", "iterator_declaration",
    "template_declaration", "macro_declaration", "converter_declaration",
}
CALLS = {"call", "call_expression", "invocation_expression", "command"}
IMPORTS = {"import_statement", "import_from_statement", "using_directive",
           "include_statement", "from_statement"}
BRANCHES = {"if", "if_statement", "elif_clause", "elif_branch", "for",
            "for_statement", "for_in_statement", "while", "while_statement",
            "switch_statement", "switch_expression", "case_statement", "of_branch",
            "except_clause", "catch_clause", "conditional_expression"}
SKIP = {"node_modules", "venv", "bin", "obj", "vendor", "dist", "build", "__pycache__"}
MAX_FILES, MAX_BYTES = 50, 512_000


def source(node, data):
    return data[node.start_byte:node.end_byte].decode("utf-8", errors="replace")


def metrics(body, data):
    structure, tokens, branches = [], 0, 0
    stack = [body]
    while stack:
        n = stack.pop()
        if n is None:
            structure.append(")")
            continue
        if "comment" in n.type:
            continue
        branches += n.type in BRANCHES
        if n.child_count:
            structure.append(("(", n.type))
            stack.append(None)
            stack.extend(reversed(n.children))
        else:
            structure.append((n.type, source(n, data)))
            tokens += 1
    # Retain identifiers and literals; matching tokens do not establish
    # equivalent scope, side effects or safe extractability.
    fingerprint = hashlib.sha256(json.dumps(structure).encode()).hexdigest()
    return {"lines": body.end_point.row - body.start_point.row + 1,
            "branches": branches, "fingerprint": fingerprint,
            "tokens": tokens}


def analyze(path, label, parser, cleanup=False):
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("file exceeds 512 KB")
    data = path.read_bytes()
    root = parser.parse(data).root_node
    nodes = [{"id": label, "kind": "file"}]
    edges, bodies = [], []
    stack = [(root, label)]
    while stack:
        n, owner = stack.pop()
        line = n.start_point.row + 1
        if n.type in DEFS:
            name = n.child_by_field_name("name")
            name = source(name, data) if name else "(anonymous)"
            ident = f"{label}:{line}:{n.start_point.column+1}:{name}"
            nodes.append({"id": ident, "kind": n.type, "name": name, "line": line})
            edges.append({"from": owner, "to": ident, "kind": "contains"})
            owner = ident
            body = n.child_by_field_name("body")
            if cleanup and body is not None and n.type not in {
                "class_definition", "class_declaration", "struct_declaration",
                "interface_declaration", "record_declaration"
            }:
                bodies.append({"id": ident, **metrics(body, data)})
        elif n.type in CALLS:
            target = n.child_by_field_name("function")
            if target is not None:
                edges.append({"from": owner, "target": source(target, data)[:160],
                              "kind": "call_candidate", "line": line})
        elif n.type in IMPORTS:
            edges.append({"from": owner, "target": source(n, data)[:200],
                          "kind": "import_syntax", "line": line})
        stack.extend((child, owner) for child in reversed(n.named_children))
    return {"file": label, "parse_error": root.has_error, "nodes": nodes,
            "edges": edges, "bodies": bodies}


def paths(root):
    if root.is_file():
        yield root
        return
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith("."))
        for name in sorted(files):
            p = Path(base) / name
            if p.suffix.lower() in LANG and not p.is_symlink():
                yield p


def report(root, cleanup=False):
    from tree_sitter_language_pack import get_parser
    parsers, results, skipped = {}, [], []
    duplicates = defaultdict(list)
    truncated = False
    for i, path in enumerate(paths(root)):
        if i >= MAX_FILES:
            truncated = True
            break
        label = path.name if root.is_file() else path.relative_to(root).as_posix()
        lang = LANG.get(path.suffix.lower())
        if lang is None or path.is_symlink():
            skipped.append({"file": label, "reason": "unsupported file or symlink"})
            continue
        try:
            if lang not in parsers:
                parsers[lang] = get_parser(lang)
            result = analyze(path, label, parsers[lang], cleanup)
        except (OSError, ValueError) as e:
            skipped.append({"file": label, "reason": str(e)})
            continue
        results.append(result)
        for body in result["bodies"]:
            key = (lang, body.pop("fingerprint"))
            if body["tokens"] >= 8 and not result["parse_error"]:
                duplicates[key].append(body["id"])
    return {"files": results, "skipped": skipped, "truncated": truncated,
            "duplicate_candidates": [v for v in duplicates.values() if len(v) > 1],
            "limitations": "Syntax only; no binding, dispatch or proven semantic equivalence."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path)
    ap.add_argument("--cleanup", action="store_true")
    args = ap.parse_args()
    if not args.path.exists():
        ap.error("path does not exist")
    try:
        print(json.dumps(report(args.path, args.cleanup), ensure_ascii=False))
    except ImportError:
        ap.exit(2, "Install tree-sitter-language-pack==0.13.0 or use manual inspection.\n")


if __name__ == "__main__":
    main()
