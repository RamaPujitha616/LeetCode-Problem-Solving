from pathlib import Path

README = Path("README.md")
GFG_FOLDER = Path("geeksforgeeks")

START = "<!-- GFG-LIST-START -->"
END = "<!-- GFG-LIST-END -->"

if not README.exists():
    raise FileNotFoundError("README.md not found")

if not GFG_FOLDER.exists():
    raise FileNotFoundError("geeksforgeeks folder not found")

files = sorted(
    p for p in GFG_FOLDER.rglob("*")
    if p.is_file() and p.suffix.lower() not in {".md", ".json"}
)

links = []
for file in files:
    relative_path = file.as_posix()
    problem_name = file.stem.replace("_", " ")
    links.append(f"- [{problem_name}](./{relative_path})")

generated_list = "\n".join(links) if links else "_No GeeksforGeeks solutions found yet._"

content = README.read_text(encoding="utf-8")

if START not in content or END not in content:
    raise ValueError("Please add the GFG start and end markers to README.md")

before, remainder = content.split(START, 1)
_, after = remainder.split(END, 1)

updated = before + START + "\n" + generated_list + "\n" + END + after

README.write_text(updated, encoding="utf-8")
print("README updated successfully!")
