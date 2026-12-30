import os
import shutil
import urllib.request

project = "edu-cdn-01"
copyright = "2026, Night"
author = "Night"

extensions = []
templates_path = []
exclude_patterns = ["_extra"]

html_theme = "alabaster"
root_doc = "index"

html_extra_path = ["_extra"]

os.makedirs(os.path.join(os.path.dirname(__file__), "_extra", "assets"), exist_ok=True)

TOTAL_VERSIONS = 2500
NAMES = ["app.html", "aeos-v4.html"]
BASE = "https://edu-cdn-01.readthedocs.io/en/latest/assets/"
SRC = "https://raw.githubusercontent.com/lolnightmare/edu-1/main/assets/v0001/"


def fetch(name):
    with urllib.request.urlopen(SRC + name, timeout=30) as r:
        return r.read()


def write_links(app):
    src = app.srcdir
    extra = os.path.join(src, "_extra")
    shutil.rmtree(os.path.join(extra, "assets"), ignore_errors=True)
    templates = {n: fetch(n) for n in NAMES}
    out = ["CDN html links", "=============", "", "Links to every html file. Each one opens on these docs.", ""]
    urls = []
    for i in range(1, TOTAL_VERSIONS + 1):
        v = "v%04d" % i
        d = os.path.join(extra, "assets", v)
        os.makedirs(d, exist_ok=True)
        out.append(v)
        out.append("-" * len(v))
        out.append("")
        for n in NAMES:
            data = templates[n].replace(b"/assets/v0001/", ("/assets/" + v + "/").encode())
            open(os.path.join(d, n), "wb").write(data)
            out.append("* `" + v + "/" + n + " <assets/" + v + "/" + n + ">`_")
            urls.append(BASE + v + "/" + n)
        out.append("")
    open(os.path.join(src, "links.rst"), "w").write("\n".join(out))
    open(os.path.join(extra, "links.txt"), "w").write("\n".join(urls) + "\n")


def setup(app):
    app.connect("builder-inited", write_links)
import os
import shutil
import urllib.request

project = "edu-cdn-01"
copyright = "2026, Night"
author = "Night"

extensions = []
templates_path = []
exclude_patterns = ["_extra"]

html_theme = "alabaster"
root_doc = "index"

html_extra_path = ["_extra"]

os.makedirs(os.path.join(os.path.dirname(__file__), "_extra", "assets"), exist_ok=True)

TOTAL_VERSIONS = 2500
NAMES = ["app.html", "aeos-v4.html"]
BASE = "https://edu-cdn-01.readthedocs.io/en/latest/assets/"
SRC = "https://edu-1.readthedocs.io/en/latest/assets/v0001/"


def fetch(name):
    with urllib.request.urlopen(SRC + name, timeout=30) as r:
        return r.read()


def write_links(app):
    src = app.srcdir
    extra = os.path.join(src, "_extra")
    shutil.rmtree(os.path.join(extra, "assets"), ignore_errors=True)
    templates = {n: fetch(n) for n in NAMES}
    out = ["CDN html links", "=============", "", "Links to every html file. Each one opens on these docs.", ""]
    urls = []
    for i in range(1, TOTAL_VERSIONS + 1):
        v = "v%04d" % i
        d = os.path.join(extra, "assets", v)
        os.makedirs(d, exist_ok=True)
        out.append(v)
        out.append("-" * len(v))
        out.append("")
        for n in NAMES:
            data = templates[n].replace(b"/assets/v0001/", ("/assets/" + v + "/").encode())
            open(os.path.join(d, n), "wb").write(data)
            out.append("* `" + v + "/" + n + " <assets/" + v + "/" + n + ">`_")
            urls.append(BASE + v + "/" + n)
        out.append("")
    open(os.path.join(src, "links.rst"), "w").write("\n".join(out))
    open(os.path.join(extra, "links.txt"), "w").write("\n".join(urls) + "\n")


def setup(app):
    app.connect("builder-inited", write_links)
