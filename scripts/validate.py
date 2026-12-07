"""Site guard-rails, run by CI on every push. Standard library only. Exit code 0 = all checks passed."""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

def check(cond, good, bad):
    print(("PASS " if cond else "FAIL ") + (good if cond else bad))
    if not cond:
        errors.append(bad)

def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()

pages = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules")]
    pages += [os.path.relpath(os.path.join(base, f), ROOT) for f in files if f.endswith(".html")]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.title, self._in_title, self.lang = [], "", False, None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._in_title = True
        for key in ("href", "src"):
            v = a.get(key)
            if v and v.startswith("/") and not v.startswith("//"):
                self.refs.append(v)
    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
    def handle_data(self, data):
        if self._in_title:
            self.title += data

check(read("CNAME").strip() == "kalpaantar.com", "CNAME is kalpaantar.com", "CNAME must contain exactly kalpaantar.com")
check(os.path.exists(os.path.join(ROOT, ".nojekyll")), ".nojekyll present", ".nojekyll is missing")

missing = []
for rel in pages:
    p = Page()
    p.feed(read(rel))
    check(bool(p.title.strip()) and bool(p.lang), f"{rel}: has <title> and lang", f"{rel}: needs a <title> and <html lang>")
    for ref in p.refs:
        path = ref.split("#")[0].split("?")[0]
        target = os.path.join(ROOT, path.lstrip("/"))
        if path.endswith("/"):
            target = os.path.join(target, "index.html")
        if path and not os.path.exists(target):
            missing.append(f"{rel} -> {ref}")
check(not missing, "all internal links and assets exist", "broken internal links: " + ", ".join(missing))

email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
allowed = {"hello@kalpaantar.com"}
found = []
for rel in pages + ["README.md"]:
    found += [f"{rel}: {m.group(0)}" for m in email.finditer(read(rel)) if m.group(0) not in allowed]
check(not found, "no personal email addresses", f"remove email addresses: {found}")

# Client names are kept out of this public repository: list them in the Actions variable BLOCKED_TERMS.
terms = [t.strip() for t in os.environ.get("BLOCKED_TERMS", "").split(",") if t.strip()]
if terms:
    blocked = re.compile("|".join(re.escape(t) for t in terms), re.I)
    hits = [rel for rel in pages + ["README.md"] if blocked.search(read(rel))]
    check(not hits, f"none of the {len(terms)} blocked terms appear", f"blocked terms found in: {hits}")
else:
    print("SKIP blocked-terms check (BLOCKED_TERMS not set)")

print("\nALL CHECKS PASSED" if not errors else f"\n{len(errors)} CHECK(S) FAILED")
sys.exit(1 if errors else 0)
