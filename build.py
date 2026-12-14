"""Static site generator. Run:  python build.py   ->  output goes to dist/"""
import os
import shutil
import stat
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
import data

ROOT = Path(__file__).parent
DIST = ROOT / "dist"


def remove_readonly(func, path, exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def time_slots(start, end):
    out = []
    for h in range(start, end):
        out.append(f"{(h - 1) % 12 + 1}:00 {'AM' if h < 12 else 'PM'}")
    return out


def main():
    tests = {t["id"]: t for t in data.TESTS}
    for p in data.PACKAGES:
        p["tests"] = [tests[i] for i in p["includes"]]
        p["worth"] = sum(t["price"] for t in p["tests"])
        p["save"] = p["worth"] - p["price"]
    for c in data.CATEGORIES:
        ids = [t["id"] for t in data.TESTS if t["cat"] == c["id"]] + data.EXTRA.get(c["id"], [])
        c["tests"] = [tests[i] for i in ids]
        for i in ids:
            tests[i].setdefault("cats", []).append(c["id"])

    env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                      autoescape=select_autoescape(["html"]))
    env.filters["inr"] = lambda n: f"₹{n:,}"

    ctx = dict(
        site=data.SITE, tests=data.TESTS, cats=data.CATEGORIES, packs=data.PACKAGES,
        popular=[tests[i] for i in data.POPULAR], days=data.DAYS, note=data.NOTE,
        slots=time_slots(data.SITE["open_from"], data.SITE["open_to"]),
        services=[t["name"] for t in data.TESTS] + [p["name"] for p in data.PACKAGES],
        cfg={"wa": data.SITE["whatsapp"], "home_fee": data.SITE["home_fee"], "name": data.SITE["name"]},
    )

    if DIST.exists():
        shutil.rmtree(DIST, onerror=remove_readonly)
    DIST.mkdir()
    shutil.copytree(ROOT / "static", DIST / "static")
    (DIST / ".nojekyll").touch()

    def render(template, out, **kw):
        root = "../" * out.count("/")
        html = env.get_template(template).render(root=root, **ctx, **kw)
        path = DIST / out
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")

    name = data.SITE["name"]
    render("home.html", "index.html", title=f"{name} – Blood Tests & Diagnostic Lab in Meerut",
           desc="Diagnostic lab in Meerut. Clear blood test prices, health packages, home sample collection and reports in 24–48 hours.")
    print("Built", sum(1 for _ in DIST.rglob("*.html")), "pages into", DIST)


if __name__ == "__main__":
    main()
