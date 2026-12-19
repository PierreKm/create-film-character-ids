from pathlib import Path
import json
import re
import zipfile

repo_root = Path(__file__).resolve().parent.parent
skills_dir = repo_root / "skills"
name = "create-film-character-ids"
root = skills_dir / name
skill = root / "SKILL.md"
errors = []

if not skill.is_file():
    errors.append("SKILL.md missing")
    text = ""
else:
    text = skill.read_text(encoding="utf-8")

if not re.fullmatch(r"[a-z0-9-]{1,63}", name):
    errors.append("invalid skill name")
if root.name != name:
    errors.append("folder/name mismatch")
if not text.startswith("---\n"):
    errors.append("frontmatter opening missing")
else:
    end = text.find("\n---\n", 4)
    if end < 0:
        errors.append("frontmatter closing missing")
        frontmatter = ""
    else:
        frontmatter = text[4:end]
    keys = re.findall(r"^([A-Za-z_][A-Za-z0-9_-]*):", frontmatter, re.M)
    if set(keys) != {"name", "description"} or len(keys) != 2:
        errors.append(f"frontmatter keys invalid: {keys}")
    if not re.search(rf"^name:\s*{re.escape(name)}\s*$", frontmatter, re.M):
        errors.append("frontmatter name mismatch")
    description = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    if not description or len(description.group(1).strip()) < 80:
        errors.append("description missing or too short")

if len(text.splitlines()) >= 500:
    errors.append("SKILL.md must stay under 500 lines")

for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
    if "://" not in target and not (root / target).is_file():
        errors.append(f"broken resource link: {target}")

for json_path in root.rglob("*.json"):
    try:
        json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"invalid JSON {json_path.relative_to(root)}: {exc}")

for unwanted in ("README.md", "CHANGELOG.md", "INSTALLATION_GUIDE.md", "QUICK_REFERENCE.md"):
    if (root / unwanted).exists():
        errors.append(f"extraneous file: {unwanted}")

required_phrases = ["identity_primary", "局部编辑", "分层重建", "FICTIONAL FILM PROP", "查看实际成品"]
for phrase in required_phrases:
    if phrase not in text:
        errors.append(f"missing core workflow phrase: {phrase}")

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        print("-", error)
    raise SystemExit(1)

dist_dir = repo_root / "dist"
dist_dir.mkdir(parents=True, exist_ok=True)
archive = dist_dir / f"{name}.skill"

with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in sorted(root.rglob("*")):
        if path.is_file():
            zf.write(path, path.relative_to(skills_dir))

with zipfile.ZipFile(archive) as zf:
    bad = zf.testzip()
    if bad:
        raise SystemExit(f"Archive CRC failure: {bad}")
    members = zf.namelist()
    if f"{name}/SKILL.md" not in members:
        raise SystemExit("Archive root structure invalid")

print("VALIDATION PASSED")
print(f"SKILL.md lines: {len(text.splitlines())}")
print(f"Packaged files: {len(members)}")
for member in members:
    print("-", member)
print(f"Archive: {archive} ({archive.stat().st_size} bytes)")
