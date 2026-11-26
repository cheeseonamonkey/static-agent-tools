"""Build portable skill-only ZIPs from the canonical plugin sources."""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist"
def build():
    OUT.mkdir(exist_ok=True)
    for root in sorted((ROOT / "plugins").iterdir()):
        if not root.is_dir():
            continue
        manifest = json.loads((root / "plugin.json").read_text())
        name = manifest["name"]
        assert root.name == name
        short = manifest["extensions"]["com.openai"]["interface"]["shortDescription"]
        archive = OUT / f"{name}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
            for file in sorted(root.rglob("*")):
                if file.is_file() and "__pycache__" not in file.parts and file.suffix != ".pyc":
                    z.write(file, file.relative_to(root))
            if name != "heavy-reasoning":
                z.write(ROOT / "shared/code_graph.py", f"skills/{name}/scripts/code_graph.py")
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            assert json.loads(z.read("plugin.json"))["name"] == name
            assert f"skills/{name}/SKILL.md" in z.namelist()
            assert "mcp.json" not in z.namelist()
            assert len(short) <= 30
        print(archive.relative_to(ROOT))


if __name__ == "__main__":
    build()
