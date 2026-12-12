name: Update LeetCode README

on:
  push:
    paths:
      - 'leetcode/**'
      - 'LeetCode/**'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  update-readme:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'

      - name: Generate numbered index
        run: python .github/scripts/update_leetcode_readme.py

      - name: Save updated README
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add README.md
          git diff --cached --quiet || git commit -m "Update LeetCode solutions index"
          git push
