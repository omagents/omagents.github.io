"""Check that internal links and assets in the built site resolve."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "public"
PATTERN = re.compile(r'(?:href|src)="(/[^"#?]*)')
EMPTY_HREFLANG = re.compile(r'<link\s+rel="alternate"\s+hreflang="[^"]+"\s+href=""\s*/?>')


def main():
    if not ROOT.is_dir():
        print("build/check_links.py: public/ not found, run zola build first", file=sys.stderr)
        return 1
    missing = set()
    bad_hreflang = []
    for page in ROOT.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        if EMPTY_HREFLANG.search(text):
            bad_hreflang.append(str(page.relative_to(ROOT)))
        for match in PATTERN.finditer(text):
            target = match.group(1)
            if target.startswith("/pagefind/"):
                continue
            path = ROOT / target.lstrip("/")
            if target.endswith("/"):
                path = path / "index.html"
            if not path.exists():
                missing.add((str(page.relative_to(ROOT)), target))
    failed = False
    if missing:
        for page, target in sorted(missing):
            print(f"{page}: missing {target}")
        print(f"{len(missing)} broken internal link(s)")
        failed = True
    if bad_hreflang:
        for page in sorted(bad_hreflang):
            print(f"{page}: empty hreflang alternate href")
        print(f"{len(bad_hreflang)} page(s) with empty hreflang")
        failed = True
    if failed:
        return 1
    print("check_links: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
