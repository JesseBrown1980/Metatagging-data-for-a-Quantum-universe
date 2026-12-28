#!/usr/bin/env python3
"""Rebuild pages_index.html and sitemap.xml for the GitHub Pages site.

Run from the root of a clone, then commit the four files it writes:
    python3 -I make_site_index.py

Only files tracked by git are listed. Dates are the dates of the last commit that touched a file.
Receipts (.hbp, .hbi) and .sha256 sidecars are left out: they are data for the checkers, not pages for a reader.
Standard library only.
"""
import hashlib
import re
import subprocess
from html import escape
from pathlib import Path
from urllib.parse import quote

SITE = "https://jessebrown1980.github.io/Metatagging-data-for-a-Quantum-universe/"
REPO = "https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe"
FOUR = "https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof"
NOTES, OTHER = {".md", ".pdf"}, {".py", ".txt"}


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], check=True, capture_output=True).stdout.decode("utf-8")


def dates():
    out, day = {}, ""
    for line in git("log", "--format=@%cs", "--name-only").splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line:
            out.setdefault(line, day)
    return out


def title(path):
    if path.suffix == ".md":
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("# "):
                return re.sub(r"[*`]", "", line[2:]).strip()
    return path.name


def order(name):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]


def item(name):
    path = quote(name)
    return (f'<li><a href="{REPO}/blob/master/{path}">{escape(title(Path(name)))}</a> '
            f'<small>{escape(name)} &middot; <a href="{SITE}{path}">raw file</a></small></li>')


def write(name, text):
    data = text.encode("utf-8")
    Path(name).write_bytes(data)
    Path(name + ".sha256").write_bytes(f"{hashlib.sha256(data).hexdigest()}  {name}".encode("ascii"))


def main():
    tracked = [f for f in git("ls-files", "-z").split("\0") if f and not f.startswith(".") and Path(f).is_file()]
    notes = sorted((f for f in tracked if Path(f).suffix.lower() in NOTES), key=order)
    other = sorted((f for f in tracked if Path(f).suffix.lower() in OTHER), key=order)
    reviews = [f for f in notes if re.fullmatch(r"docs/REVIEW\d+\.md", f)][::-1]
    rest = [f for f in notes if f not in reviews]
    blocks = [("Reviews, newest first", reviews), ("Other notes and papers", rest), ("Programs and text files", other)]
    body = "\n".join(f"<h2>{h}</h2>\n<ul>\n" + "\n".join(map(item, fs)) + "\n</ul>" for h, fs in blocks)
    write("pages_index.html", f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lattice Yang-Mills reviews, notes and exact checkers: index of all files</title>
<meta name="description" content="Index of Jesse Brown's repository: numbered reviews on SU(2) lattice Yang-Mills theory at strong coupling, exact integer checkers, and earlier notes. The mass gap problem is open.">
<style>body{{font:16px/1.6 system-ui,sans-serif;max-width:60rem;margin:auto;padding:2rem 1rem}}li{{margin:.35rem 0;overflow-wrap:anywhere}}small{{color:#555}}</style>
</head><body>
<h1>Index of all reviews, notes and programs</h1>
<p>Repository: <a href="{REPO}">Metatagging-data-for-a-Quantum-universe</a>, by Jesse Brown.
Companion repository: <a href="{FOUR}">four-dimensional Yang-Mills</a>, which holds the current status of the Yang-Mills results.</p>
<p>The Yang-Mills mass gap problem is open. The reviews are partial results at fixed lattice spacing, without external review. Later reviews correct or withdraw parts of earlier ones, so read the newest first.</p>
{body}
<p><a href="{SITE}">Front page</a></p>
</body></html>
""")
    day = dates()
    rows = [f"<url><loc>{SITE}</loc></url>", f"<url><loc>{SITE}pages_index.html</loc></url>"]
    rows += [f"<url><loc>{SITE}{escape(quote(f))}</loc><lastmod>{day[f]}</lastmod></url>" for f in notes + other if f in day]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")
    print(f"{len(reviews)} reviews, {len(rest)} other notes, {len(other)} programs and text files; {len(rows)} addresses in sitemap.xml")


main()
