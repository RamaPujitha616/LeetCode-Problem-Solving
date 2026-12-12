import json
import re
import urllib.request
from pathlib import Path
from urllib.parse import quote

START = "<!-- AUTO-LEETCODE-START -->"
END = "<!-- AUTO-LEETCODE-END -->"

ROOT = Path(".")
README = ROOT / "README.md"
FOLDERS = ["leetcode", "LeetCode"]


def normalize(text):
    text = re.sub(r"\.[^.]+$", "", text)
    text = text.lower()
    text = re.sub(r"^(leetcode\s+)+", "", text)
    text = re.sub(r"^(easy|medium|hard)\s+", "", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def get_problems():
    url = "https://leetcode.com/api/problems/all/"
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    problems = {}

    for item in data["stat_status_pairs"]:
        stat = item["stat"]
        title = stat["question__title"]
        number = int(stat["frontend_question_id"])

        problems[normalize(title)] = (number, title)

    return problems


def main():
    problems = get_problems()
    found = {}

    for folder in FOLDERS:
        root = ROOT / folder

        if not root.exists():
            continue

        for file in root.rglob("*"):
            if not file.is_file():
                continue

            name = normalize(file.stem)

            for title_key, problem in problems.items():
                if title_key and title_key in name:
                    number, title = problem
                    path = quote(file.as_posix(), safe="/")
                    found[number] = (title, path)
                    break

    rows = [
        START,
        "## My LeetCode Solutions",
        "",
        "| No. | Problem | Solution |",
        "|---:|---|---|"
    ]

    for number, (title, path) in sorted(found.items()):
        rows.append(
            f"| {number} | {title} | [View Solution]({path}) |"
        )

    rows.extend([END, ""])

    section = "\n".join(rows)

    old = README.read_text(encoding="utf-8") if README.exists() else ""

    if START in old and END in old:
        before = old.split(START)[0]
        after = old.split(END, 1)[1]
        updated = before + section + after
    else:
        updated = old.rstrip() + "\n\n" + section

    README.write_text(updated, encoding="utf-8")

    print("README updated with", len(found), "solutions.")


if __name__ == "__main__":
    main()
