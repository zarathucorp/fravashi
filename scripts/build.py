"""Rebuild the portable prompt and installable Agent Skill ZIP (stdlib only)."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 8000
skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
match = re.fullmatch(r"---\n(.*?)\n---\n\n(.*)", skill, flags=re.S)
if not match or not re.search(r"^name: fravashi$", match.group(1), re.M):
    raise SystemExit("Invalid SKILL.md frontmatter or skill name")
if not re.search(r"^description: .+", match.group(1), re.M):
    raise SystemExit("Missing skill description")
prompt = match.group(2)
counts = (len(prompt), len(prompt.encode("utf-16-le")) // 2, len(prompt.encode("utf-8")))
if max(counts) > LIMIT:
    raise SystemExit(f"Prompt exceeds conservative {LIMIT} limit: {counts}")
(ROOT / "PROMPT.md").write_text(prompt, encoding="utf-8", newline="\n")
files = ("SKILL.md", "assets/FRAVASHI.template.md", "examples/FRAVASHI.example.md")
for rel in files:
    if not (ROOT / rel).is_file():
        raise SystemExit(f"Missing required file: {rel}")
(ROOT / "dist").mkdir(exist_ok=True)
out = ROOT / "dist/fravashi-skill.zip"
with ZipFile(out, "w", compression=ZIP_DEFLATED) as z:
    for rel in files:
        z.write(ROOT / rel, "fravashi/" + rel)
with ZipFile(out) as z:
    assert z.testzip() is None
    assert z.read("fravashi/SKILL.md") == (ROOT / "SKILL.md").read_bytes()
print(f"PROMPT.md: {counts[0]} characters; {counts[1]} UTF-16 units; {counts[2]} UTF-8 bytes")
print(f"Built {out.relative_to(ROOT)}")
