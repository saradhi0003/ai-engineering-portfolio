#!/usr/bin/env python3
"""Check that every link in the portfolio Markdown files resolves.

Relative paths must exist in the repository. HTTP(S) URLs must return 200
when requested signed out. Placeholder demo cells fail the check.
"""

from __future__ import annotations

import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_FILES = [
    ROOT / "README.md",
    ROOT / "docs" / "ONE-PAGER.md",
    ROOT / "SECURITY.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / ".github" / "pull_request_template.md",
    ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.md",
    ROOT / ".github" / "ISSUE_TEMPLATE" / "feature_request.md",
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HREF_RE = re.compile(r"""(?:href|src)=["']([^"']+)["']""", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"Demo:\s*_placeholder_|_placeholder_", re.IGNORECASE)
USER_AGENT = "ai-engineering-portfolio-link-check/1.0"
TIMEOUT_SECONDS = 25
RETRIES = 3


def iter_targets(text: str) -> list[str]:
    targets = LINK_RE.findall(text)
    targets.extend(HREF_RE.findall(text))
    cleaned: list[str] = []
    for raw in targets:
        target = raw.strip().split()[0].strip("<>")
        if target:
            cleaned.append(target)
    return cleaned


def check_http(url: str) -> tuple[bool, str]:
    last_error = "unknown error"
    for attempt in range(1, RETRIES + 1):
        request = urllib.request.Request(
            url,
            method="GET",
            headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                status = response.getcode()
                final_url = response.geturl()
                if status == 200 and "deployment-expired" not in final_url and "/login?" not in final_url:
                    return True, f"200 {final_url}"
                last_error = f"HTTP {status} {final_url}"
        except urllib.error.HTTPError as exc:
            last_error = f"HTTP {exc.code} {url}"
            if exc.code in {429, 500, 502, 503, 504} and attempt < RETRIES:
                time.sleep(attempt * 2)
                continue
            return False, last_error
        except Exception as exc:  # noqa: BLE001 - report any fetch failure
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt < RETRIES:
                time.sleep(attempt * 2)
                continue
            return False, last_error
    return False, last_error


def check_relative(source: Path, target: str) -> tuple[bool, str]:
    path_part = target.split("#", 1)[0]
    if not path_part:
        return True, "in-page anchor"
    resolved = (source.parent / path_part).resolve()
    try:
        resolved.relative_to(ROOT)
    except ValueError:
        return False, f"path escapes repository: {target}"
    if resolved.exists():
        return True, str(resolved.relative_to(ROOT))
    return False, f"missing file: {target}"


def main() -> int:
    failures: list[str] = []
    checked_http: dict[str, tuple[bool, str]] = {}

    for markdown_path in MARKDOWN_FILES:
        if not markdown_path.exists():
            failures.append(f"{markdown_path.relative_to(ROOT)}: file is missing")
            continue
        text = markdown_path.read_text(encoding="utf-8")
        rel = markdown_path.relative_to(ROOT)
        if PLACEHOLDER_RE.search(text):
            failures.append(f"{rel}: contains _placeholder_")
        for target in iter_targets(text):
            if target.startswith(("mailto:", "javascript:")):
                failures.append(f"{rel}: disallowed link {target}")
                continue
            if target.startswith("#"):
                continue
            if target.startswith(("http://", "https://")):
                if target not in checked_http:
                    checked_http[target] = check_http(target)
                ok, detail = checked_http[target]
                status = "OK" if ok else "FAIL"
                print(f"{status}\t{rel}\t{target}\t{detail}")
                if not ok:
                    failures.append(f"{rel}: {target} -> {detail}")
                continue
            ok, detail = check_relative(markdown_path, target)
            status = "OK" if ok else "FAIL"
            print(f"{status}\t{rel}\t{target}\t{detail}")
            if not ok:
                failures.append(f"{rel}: {target} -> {detail}")

    if failures:
        print("\nLink check failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"\nChecked {len(checked_http)} unique HTTP(S) URLs. All links resolved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
