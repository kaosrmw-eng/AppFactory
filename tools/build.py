"""Build both AppFactory downloads from the editable skill source."""
import argparse
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "apple-app-delivery"
SECTIONS = (
    "references/kickoff.md", "references/learning.md",
    "references/idea-to-prototype.md", "assets/product-brief.md",
    "references/review-preflight.md", "references/product-and-launch.md",
    "references/native-development.md", "assets/capture-plan.md",
    "references/website-and-guides.md", "references/review-demo.md",
    "references/apple-distribution.md", "references/maintenance.md",
    "assets/release-record.md",
)
FILES = (*SECTIONS, "CHANGELOG.md", "LICENSE", "README.md", "SKILL.md",
         "agents/openai.yaml", "scripts/evidence.py", "assets/Start.html")


def render():
    sources = {name: (SKILL / name).read_text(encoding="utf-8").strip() for name in SECTIONS}
    intro = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    version = re.search(r'  version: "([^"]+)"', intro).group(1)
    title, body = intro.split("\n---\n", 1)[1].strip().split("\n", 1)
    body = re.sub(r"## Optional evidence check.*?(?=## Authority follows)", "", body, flags=re.S)
    if (SKILL / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
        raise ValueError("License copies disagree")
    if any(version not in path.read_text(encoding="utf-8")
           for path in [ROOT / "README.md", SKILL / "CHANGELOG.md", SKILL / "README.md"]):
        raise ValueError("Version mismatch")
    def link(match):
        heading = sources[match[2]].splitlines()[0].lstrip("# ")
        anchor = heading.lower().replace(" ", "-")
        return f"[{match[1]}](#{anchor})"
    body = re.sub(r"\[([^\]]+)\]\(((?:references|assets)/[^)]+)\)", link, body)
    parts = [title, f"**Version {version} · Vatican Assassin Edition · Rich Washburn**",
             "Attach this document to your agent. Try “Use AppFactory to take my idea through launch. "
             "Check my tools, interview me once and carry one real example through testing, the website and App Review.” "
             "All workflows and worksheets follow. Use the manual checks in this edition.",
             body.strip()]
    for content in sources.values():
        fenced = False
        lines = []
        for line in content.splitlines():
            if line.startswith("```"):
                fenced = not fenced
            if not fenced and re.match(r"^#{1,5} ", line):
                line = "#" + line
            lines.append(line)
        if fenced:
            raise ValueError("Unclosed code block")
        parts.append("\n".join(lines))
    parts.extend(["## License", (ROOT / "LICENSE").read_text(encoding="utf-8").strip()])
    archive = BytesIO()
    with ZipFile(archive, "w") as bundle:
        for name in sorted(FILES):
            info = ZipInfo(SKILL.name + "/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, (SKILL / name).read_bytes(), compress_type=ZIP_DEFLATED,
                            compresslevel=9)
    return {"AppFactory.md": ("\n\n".join(parts) + "\n").encode(),
            "apple-app-delivery.zip": archive.getvalue()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in render().items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_bytes() != data:
                raise SystemExit("Rebuild " + name)
        else:
            path.write_bytes(data)
        print(name, len(data), "bytes")
