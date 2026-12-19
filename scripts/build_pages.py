#!/usr/bin/env python3
"""Generate the site's HTML pages from the reviewed copy.

Usage:
    python scripts/build_pages.py           write the pages into site/
    python scripts/build_pages.py --check   exit 1 if site/ differs from the copy

Inputs: copy/en.md and copy/zh-CN.md (the text, reviewed by the maintainer)
and the screenshots in site/assets/shots (made by scripts/build_images.py).
Outputs: the six pages, 404.html, sitemap.xml, llms.txt, llms-full.txt, and
zh-cn/llms-full.txt. The generated files are committed; do not edit them by hand.
"""

from __future__ import annotations

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
COPY = ROOT / "copy"
ORIGIN = "https://aoraw.org"

# Update these together for each release (and the date in home.release in copy/*.md).
VERSION = "0.3.9"
RELEASE_DATE = "2026-12-18"
UPDATED = "2026-12-18"  # sitemap lastmod
BUILDS = "https://static.aoraw.org/updates/v1/stable/builds/3018"
# Windows has a later build of the same version (Intel Iris Xe start correction).
WINDOWS_BUILDS = "https://static.aoraw.org/updates/v1/stable/builds/3019"

REPO = "https://github.com/zidage/AltRaw"
RELEASES = f"{REPO}/releases"
ISSUES = f"{REPO}/issues"
STABLE_NOTES = f"{RELEASES}/tag/v{VERSION}"

# Windows and macOS come from the update server; the Linux AppImage only from GitHub Releases.
DOWNLOAD = {
    "windows": f"{WINDOWS_BUILDS}/windows-x86_64/AltRaw-0.3.9-Windows-AMD64.exe",
    "mac": f"{BUILDS}/macos-arm64/AltRaw-0.3.9-Darwin-arm64.dmg",
    "linux": f"{RELEASES}/download/v{VERSION}/AltRaw-0.3.9-Linux-x86_64.AppImage",
}
CHECKSUMS = {
    "windows": f"{WINDOWS_BUILDS}/windows-x86_64/SHA256SUMS-windows-x86_64.txt",
    "mac": f"{BUILDS}/macos-arm64/SHA256SUMS-macos-arm64.txt",
}
# SHA-256 of each file: the SHA256SUMS files above and, for Linux, the release notes.
SHA256 = {
    "windows": "877535f3ca342263d6b355ae9a5d0df15d477ea8645db1c4282c7b01be6c5063",
    "mac": "e3241d767b612ac5df187178b2c2d265cba9a59a1c15d564c15ce5dc48f2de47",
    "linux": "74c4adaec1243b27de4bfdb6953c0ee9ea0de811d3746b32029e0d79582325a7",
}
# The last release with CUDA, OpenCL, and Metal, for GPUs without Vulkan 1.3 ({legacy} in the copy).
LEGACY = f"{RELEASES}/tag/v0.3.8-preview"

# A Windows build for AMD GPUs, only on GitHub Releases and not in the in-app update. The Windows
# button offers it beside the official build. Set HOTFIX = None to remove the choice.
HOTFIX: dict | None = None
# Example: {"download": f"{RELEASES}/download/v0.3.8-hotfix/AlcedoStudio-0.3.8-Windows-AMD64.exe",
#           "sha256": "17399d2c9594ee9f57738463a048476d5cb6ce9cfe3f3a53c70eca571028ae0f"}

# The preview on GitHub Releases, shown beside the stable version on the download page and
# announced on the home page. It is not offered through the in-app update. Set PREVIEW = None when
# there is no preview (for example once the final version is out).
PREVIEW: dict | None = None
# Example: {"version": "0.3.9", "date": "YYYY-MM-DD", "notes": <release page>,
#           "download": {"windows": ..., "mac": ..., "linux": ...}, "sha256": {<same keys>: ...}}
# with the strings download.preview.* and home.preview, home.preview.link in copy/*.md.
LICENSE = f"{REPO}/blob/main/LICENSE"
CLI_REFERENCE = "https://github.com/zidage/alcedo-skills/blob/main/skills/alcedo/references/README.md"

# Feature areas that go into the featureList of the structured data.
FEATURE_LIST_SKIP = {"models", "app", "requirements", "components", "credits"}
WIDTHS = (1280, 1920, 2560)


@dataclass
class Section:
    id: str
    title: str
    lead: str = ""
    media: dict[int, list[str]] = field(default_factory=dict)
    rows: list[tuple[str, str | None, str]] = field(default_factory=list)


@dataclass
class Lang:
    code: str  # html lang
    tag: str  # screenshot tag
    prefix: str  # URL path prefix
    og_locale: str
    docs: str
    card: str
    strings: dict[str, str] = field(default_factory=dict)
    sections: list[Section] = field(default_factory=list)


LANGS = {
    "en": Lang("en", "en", "/", "en_US", "https://zidage.github.io/AlcedoStudio_docs/en/docs/intro", "social-card.png"),
    "zh-CN": Lang("zh-CN", "zh", "/zh-cn/", "zh_CN", "https://zidage.github.io/AlcedoStudio_docs/docs/intro", "social-card-zh.png"),
}
COPY_FILES = {"en": "en.md", "zh-CN": "zh-CN.md"}


# --------------------------------------------------------------------------- copy

def parse_copy(lang: Lang) -> None:
    path = COPY / COPY_FILES[lang.code]
    text = path.read_text(encoding="utf-8")
    if "待确认" in text.split("\n## ", 1)[1]:
        raise SystemExit(f"{path.name}: unconfirmed facts ([待确认]) must be resolved before building")
    lang.strings.clear()
    lang.sections.clear()
    current: Section | None = None
    for line in text.splitlines():
        if m := re.match(r"^### (\w+): (.+)$", line):
            current = Section(m[1], m[2])
            lang.sections.append(current)
        elif line.startswith("## "):
            current = None
        elif current and line.startswith(("@shot ", "@media ", "@note ")):
            current.media.setdefault(len(current.rows), []).append(line)
        elif current and (m := re.match(r"^- \*\*(.+?)\*\*\s*(?:[(（](\d+\.\d+\.\d+)[)）])?\s*[:：]\s*(.+)$", line)):
            current.rows.append((m[1], m[2], m[3]))
        elif not current and (m := re.match(r"^- ([a-z][\w.]+): (.+)$", line)):
            lang.strings[m[1]] = m[2]
        elif current and line.strip() and not line.startswith("-") and not current.rows:
            current.lead = f"{current.lead} {line.strip()}".strip()


def fill(text: str) -> str:
    text = text.replace("{version}", VERSION).replace("{releases}", RELEASES).replace("{issues}", ISSUES)
    text = text.replace("{legacy}", LEGACY)
    return text.replace("{preview}", PREVIEW["version"]) if PREVIEW else text


def inline(text: str) -> str:
    """Copy markup to HTML: `code` and [text](url)."""
    out = html.escape(fill(text), quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', out)


def plain(text: str) -> str:
    """Copy markup to plain text, for attributes and structured data."""
    out = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", fill(text))
    return out.replace("`", "")


def attr(text: str) -> str:
    return html.escape(plain(text), quote=True)


# --------------------------------------------------------------------------- pages

KINDS = {"home": "", "features": "features/", "download": "download/"}


@dataclass
class Page:
    lang: Lang
    kind: str  # a key of KINDS

    @property
    def path(self) -> str:
        return self.lang.prefix + KINDS[self.kind]

    @property
    def file(self) -> Path:
        return SITE / self.path.lstrip("/") / "index.html"

    @property
    def url(self) -> str:
        return ORIGIN + self.path

    def rel(self, target: str) -> str:
        """Relative URL from this page to a site path such as /assets/x.css or /zh-cn/."""
        depth = self.path.count("/") - 1
        return "../" * depth + target.lstrip("/") if target != "/" or depth else "./"

    def counterpart(self) -> "Page":
        other = LANGS["zh-CN" if self.lang.code == "en" else "en"]
        return Page(other, self.kind)


def shot_tag(shot: str, lang: Lang) -> str:
    for tag in (lang.tag, "en"):
        if (SITE / "assets" / "shots" / f"{shot}-{tag}-1920.webp").is_file():
            return tag
    raise SystemExit(f"missing screenshot: assets/shots/{shot}-en-*.avif (run scripts/build_images.py)")


def picture(page: Page, shot: str, alt: str, sizes: str, eager: bool = False) -> str:
    tag = shot_tag(shot, page.lang)
    base = f"/assets/shots/{shot}-{tag}"
    with Image.open(SITE / f"{base.lstrip('/')}-2560.avif") as im:
        width, height = im.size
    srcset = ", ".join(f"{page.rel(f'{base}-{w}.avif')} {w}w" for w in WIDTHS)
    decorative = ' role="presentation"' if not alt else ""
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<picture><source type="image/avif" srcset="{srcset}" sizes="{sizes}">'
        f'<img src="{page.rel(f"{base}-1920.webp")}" width="{width}" height="{height}" alt="{attr(alt)}"{decorative} {loading} decoding="async"></picture>'
    )


def os_icon(name: str) -> str:
    """Windows, Apple, and Linux logos from Simple Icons 16.39.0 (CC0-1.0), in scripts/icons/."""
    path = re.search(r' d="([^"]+)"', (ROOT / "scripts" / "icons" / f"{name}.svg").read_text(encoding="utf-8"))[1]
    return f'<svg class="os" viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>'


OS = {"windows": "windows", "mac": "apple", "linux": "linux"}
CHEVRON = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
DOWNLOAD_ICON = '<svg class="dl" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>'


def windows_choice(t, summary: str, summary_class: str, details_class: str = "choice") -> str:
    """The Windows button opens the two Windows builds: official and AMD GPU Hotfix. No script."""
    items = ((DOWNLOAD["windows"], "official"), (HOTFIX["download"], "hotfix"))
    menu = "".join(
        f'<a href="{href}"><span><b>{t(f"download.windows.{k}")}</b>'
        f'<small>{t(f"download.windows.{k}.note")}</small></span>{DOWNLOAD_ICON}</a>' for href, k in items)
    return (f'<details class="{details_class}"><summary class="{summary_class}">{summary}{CHEVRON}</summary>'
            f'<div class="choice__menu">{menu}</div></details>')


def json_ld(data: dict) -> str:
    text = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{text}\n</script>'


def structured_data(page: Page, title: str, description: str) -> str:
    lang, s = page.lang, page.lang.strings
    home = Page(lang, "home")
    app_id = f"{ORIGIN}/#software"
    website = {"@type": "WebSite", "@id": f"{ORIGIN}/#website", "name": "AltRaw", "url": f"{ORIGIN}/",
               "inLanguage": ["en", "zh-CN"]}
    if page.kind == "home":
        features = [plain(x.title) for x in lang.sections if x.id not in FEATURE_LIST_SKIP]
        app = {
            "@type": "SoftwareApplication",
            "@id": app_id,
            "name": "AltRaw",
            "description": plain(description),
            "url": home.url,
            "applicationCategory": "MultimediaApplication",
            "applicationSubCategory": plain(s["home.tagline"]),
            "operatingSystem": "Windows 10, Windows 11, macOS 13.3 or later (Apple Silicon), Linux (x86_64)",
            "softwareVersion": VERSION,
            "datePublished": RELEASE_DATE,
            "downloadUrl": [DOWNLOAD["windows"], DOWNLOAD["mac"], DOWNLOAD["linux"]],
            "releaseNotes": STABLE_NOTES,
            "softwareHelp": {"@type": "CreativeWork", "url": lang.docs},
            "license": "https://www.apache.org/licenses/LICENSE-2.0",
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "image": f"{ORIGIN}/assets/icon-512.png",
            "screenshot": f"{ORIGIN}/assets/shots/home-{shot_tag('home', lang)}-2560.avif",
            "featureList": features,
            "sameAs": [REPO],
            "inLanguage": lang.code,
        }
        code = {
            "@type": "SoftwareSourceCode",
            "name": "AltRaw source code",
            "codeRepository": REPO,
            "programmingLanguage": ["C++", "QML"],
            "license": "https://www.apache.org/licenses/LICENSE-2.0",
            "targetProduct": {"@id": app_id},
        }
        graph = [website, app, code]
    else:
        graph = [
            website,
            {"@type": "WebPage", "@id": page.url, "url": page.url, "name": plain(title), "description": plain(description),
             "inLanguage": lang.code, "about": {"@id": app_id}, "isPartOf": {"@id": f"{ORIGIN}/#website"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "AltRaw", "item": home.url},
                {"@type": "ListItem", "position": 2, "name": plain(s[f"{page.kind}.title"]), "item": page.url},
            ]},
        ]
    return json_ld({"@context": "https://schema.org", "@graph": graph})


def head(page: Page, title: str, description: str) -> str:
    lang = page.lang
    en, zh = Page(LANGS["en"], page.kind), Page(LANGS["zh-CN"], page.kind)
    other = page.counterpart()
    card = f"{ORIGIN}/assets/{lang.card}"
    t, d = attr(title), attr(description)
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{page.url}">
<link rel="alternate" hreflang="en" href="{en.url}">
<link rel="alternate" hreflang="zh-CN" href="{zh.url}">
<link rel="alternate" hreflang="x-default" href="{en.url}">
<meta property="og:site_name" content="AltRaw">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{page.url}">
<meta property="og:image" content="{card}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{lang.og_locale}">
<meta property="og:locale:alternate" content="{other.lang.og_locale}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{card}">
<link rel="icon" href="{page.rel('/assets/icon-32.png')}" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{page.rel('/assets/icon-180.png')}">
<link rel="alternate" type="text/plain" href="{page.rel('/llms.txt')}" title="llms.txt">
<link rel="stylesheet" href="{page.rel('/assets/site.css')}">
{structured_data(page, title, description)}
</head>"""


def header(page: Page) -> str:
    s = page.lang.strings
    home, features, download = (Page(page.lang, kind) for kind in ("home", "features", "download"))
    other = page.counterpart()
    current = lambda kind: ' aria-current="page"' if page.kind == kind else ""
    return f"""<a class="skip-link" href="#main">{inline(s["nav.skip"])}</a>
<header class="bar"><div class="bar__in">
<a class="brand" href="{page.rel(home.path)}"><img src="{page.rel('/assets/icon-180.png')}" width="30" height="30" alt="">AltRaw</a>
<nav aria-label="{attr(s['nav.label'])}">
<a href="{page.rel(features.path)}"{current("features")}>{inline(s["nav.features"])}</a>
<a class="bar__download" href="{page.rel(download.path)}"{current("download")}>{inline(s["nav.download"])}</a>
<a href="{page.lang.docs}">{inline(s["nav.docs"])}</a>
<a href="{REPO}">{inline(s["nav.source"])}</a>
<a href="{page.rel(other.path)}?lang={other.lang.code}" lang="{other.lang.code}" hreflang="{other.lang.code}">{inline(s["nav.language"])}</a>
</nav>
</div></header>"""


def footer(page: Page) -> str:
    s = page.lang.strings
    home, features, download = (Page(page.lang, kind) for kind in ("home", "features", "download"))
    other = page.counterpart()
    return f"""<footer class="foot">
<nav aria-label="{attr(s['footer.label'])}">
<a href="{page.rel(home.path)}">{inline(s["nav.home"])}</a>
<a href="{page.rel(features.path)}">{inline(s["nav.features"])}</a>
<a href="{page.rel(download.path)}">{inline(s["nav.download"])}</a>
<a href="{page.lang.docs}">{inline(s["nav.docs"])}</a>
<a href="{REPO}">{inline(s["nav.source"])}</a>
<a href="{ISSUES}">{inline(s["footer.issues"])}</a>
<a href="{LICENSE}">{inline(s["footer.license"])}</a>
<a href="{page.rel(features.path)}#credits">{inline(s["footer.credits"])}</a>
<a href="{page.rel(other.path)}?lang={other.lang.code}" lang="{other.lang.code}" hreflang="{other.lang.code}">{inline(s["nav.language"])}</a>
</nav>
<p>{inline(s["footer.copyright"])}</p>
</footer>"""


def document(page: Page, title: str, description: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="{page.lang.code}">
{head(page, title, description)}
<body>
{header(page)}
<main id="main">
{body}
</main>
{footer(page)}
</body>
</html>
"""


def home_page(page: Page) -> str:
    s = page.lang.strings
    t = lambda key: inline(s[key])
    features, download = Page(page.lang, "features"), Page(page.lang, "download")
    preview = ""
    if PREVIEW:
        preview = f'<p class="preview-note">{t("home.preview")} <a href="{page.rel(download.path)}#preview">{t("home.preview.link")}</a></p>'
    shot = picture(page, "home", s["home.screenshot.alt"], "130vw", eager=True)
    panels = picture(page, "home", "", "130vw", eager=True)
    def home_action(k: str) -> str:
        if k == "windows" and HOTFIX:
            return windows_choice(t, f'{os_icon(OS[k])}{t(f"home.download.{k}")}', "action--primary",
                                  "choice choice--float")
        return f'<a class="action--primary" href="{DOWNLOAD[k]}">{os_icon(OS[k])}{t(f"home.download.{k}")}</a>'

    actions = "".join(
        f'<div>{home_action(k)}<small>{t(f"home.download.{k}.note")}</small></div>' for k in OS)
    body = f"""<section class="hero">
{shot}
<div class="left" aria-hidden="true">{panels}</div>
<div class="right" aria-hidden="true">{panels}</div>
<div class="word"><h1>AltRaw</h1><p>{t("home.tagline")}</p></div>
</section>
<section class="release" id="download">
<div class="version"><p>{t("home.release")} <a href="{STABLE_NOTES}">{t("home.release.notes")}</a></p>
<a href="{page.rel(features.path)}">{t("home.features")} →</a></div>
<div class="actions">{actions}</div>
<p class="warning">{t("home.warning")} <a href="{page.rel(download.path)}#before-update">{t("home.warning.link")}</a></p>
{preview}
<nav class="more"><a href="{page.rel(download.path)}">{t("home.all")}</a>
<a href="{page.rel(download.path)}#checksums">{t("home.checksums")}</a>
<a href="{RELEASES}">{t("home.older")}</a><a href="{CLI_REFERENCE}">{t("home.cli")}</a></nav>
</section>"""
    return document(page, s["home.meta.title"], s["home.meta.description"], body)



def platform(os: str, href: str, title: str, note: str) -> str:
    return f'<a class="action action--primary" href="{href}">{os_icon(OS[os])}<span><b>{title}</b><small>{note}</small></span></a>'


def download_page(page: Page) -> str:
    s = page.lang.strings
    t = lambda key: inline(s[key])
    names = {"windows": "Windows", "mac": "macOS", "linux": "Linux"}
    notes = "".join(f"<li>{t(k)}</li>" for k in s if k.startswith("download.stable.note."))
    sums = "".join(
        f'<div><dt>{DOWNLOAD[k].rsplit("/", 1)[1]}</dt><dd><code>{SHA256[k]}</code></dd></div>' for k in names)
    if HOTFIX:
        sums += (f'<div><dt>{HOTFIX["download"].rsplit("/", 1)[1]}, {t("download.windows.hotfix")}</dt>'
                 f'<dd><code>{HOTFIX["sha256"]}</code></dd></div>')

    def stable_platform(k: str) -> str:
        title, note = t(f"download.stable.{k}"), t(f"download.stable.{k}.note")
        if k == "windows" and HOTFIX:
            return windows_choice(t, f"{os_icon(OS[k])}<span><b>{title}</b><small>{note}</small></span>",
                                  "action action--primary")
        return platform(k, DOWNLOAD[k], title, note)

    stable = f"""<section class="channel" id="stable" aria-labelledby="stable-title">
<h2 id="stable-title">{t("download.stable.title")}</h2>
<div class="platforms">
{"".join(stable_platform(k) for k in names)}
</div>
<h3 id="before-update">{t("download.stable.notes.title")}</h3>
<ul class="channel__notes">{notes}</ul>
<details class="sums" id="checksums"><summary>{t("download.checksums")}</summary><dl>{sums}</dl></details>
<p class="channel__links"><a href="{STABLE_NOTES}">{t("download.notes")}</a></p>
</section>"""
    if not PREVIEW:
        channels = stable
    else:
        sums = "".join(
            f'<div><dt>{PREVIEW["download"][k].rsplit("/", 1)[1]}</dt><dd><code>{PREVIEW["sha256"][k]}</code></dd></div>'
            for k in names)
        notes = "".join(f"<li>{t(k)}</li>" for k in s if k.startswith("download.preview.note."))
        preview = f"""<section class="channel" id="preview" aria-labelledby="preview-title">
<h2 id="preview-title">{t("download.preview.title")}</h2>
<div class="platforms">
{"".join(platform(k, PREVIEW["download"][k], t(f"download.preview.{k}"), t(f"download.preview.{k}.note")) for k in names)}
</div>
<h3>{t("download.preview.notes.title")}</h3>
<ul class="channel__notes">{notes}</ul>
<details class="sums"><summary>{t("download.checksums")}</summary><dl>{sums}</dl></details>
<p class="channel__links"><a href="{PREVIEW["notes"]}">{t("download.notes")}</a></p>
</section>"""
        channels = stable + "\n" + preview
    body = f"""<section class="download">
<h1 class="page-title">{t("download.title")}</h1>
<div class="channels">
{channels}
</div>
<p class="download__older">{t("download.older")}</p>
</section>"""
    return document(page, s["download.meta.title"], s["download.meta.description"], body)


def media_block(page: Page, section: Section, directive: str) -> str:
    kind, value = directive.split(" ", 1)
    if kind == "@shot":
        shot = picture(page, section.id, value, "(max-width: 800px) 92vw, 69vw", section.id == "raw")
        tag = shot_tag(section.id, page.lang)
        url = page.rel(f"/assets/shots/{section.id}-{tag}-1920.webp")
        return f'<a class="screen" href="{url}">{shot}</a>'
    if kind == "@note":
        return f'<p class="source">{inline(value)}</p>'
    layout, *fields = value.split(" | ")
    if not re.fullmatch("[a-z]+", layout) or not fields or len(fields) % 2:
        raise ValueError(directive)
    figures = []
    for filename, caption in zip(fields[::2], fields[1::2]):
        if not re.fullmatch(r"[\w-]+\.(jpg|png|webp|svg)", filename):
            raise ValueError(filename)
        path = SITE / "assets" / "features" / filename
        if path.suffix == ".svg":
            root = ET.parse(path).getroot()
            width, height = root.attrib["viewBox"].split()[2:]
        else:
            with Image.open(path) as im:
                width, height = im.size
        url = page.rel("/assets/features/" + filename)
        figures.append(
            f'<figure><a href="{url}"><img src="{url}" width="{width}" height="{height}" '
            f'loading="lazy" decoding="async" alt="{attr(caption)}"></a>'
            f'<figcaption>{inline(caption)}</figcaption></figure>')
    return f'<div class="gallery {layout}">{"".join(figures)}</div>'


def feature_section(page: Page, section: Section) -> str:
    s = page.lang.strings
    parts = [f'<section id="{section.id}"><h2>{inline(section.title)}</h2>']
    if section.lead:
        parts.append(f'<p>{inline(section.lead)}</p>')
    for index in range(len(section.rows) + 1):
        for directive in section.media.get(index, []):
            parts.append(media_block(page, section, directive))
        if index == len(section.rows):
            break
        term, since, text = section.rows[index]
        version = f" ({since})" if since else ""
        parts.append(f'<div class="entry"><h3>{inline(term)}{version}</h3><p>{inline(text)}</p></div>')
        if section.id == "raw" and index == 0:
            parts.append(f'<div class="refs"><a href="{REPO}/blob/main/docs/supported_cameras.md">{inline(s["features.cameras"])}</a>'
                         f'<a href="{REPO}/blob/main/docs/supported_raw_formats.md">{inline(s["features.formats"])}</a></div>')
        if section.id == "cli" and index == 0:
            parts.append(f'<div class="refs"><a href="{CLI_REFERENCE}">{inline(s["home.cli"])}</a></div>')
    parts.append("</section>")
    return "\n".join(parts)


def features_page(page: Page) -> str:
    s = page.lang.strings
    links = "".join(f'<a href="#{x.id}">{inline(x.title)}</a>' for x in page.lang.sections)
    sections = "\n".join(feature_section(page, x) for x in page.lang.sections)
    body = f"""<div class="catalog">
<aside><h1>{inline(s["features.title"])}</h1><nav aria-label="{attr(s["features.contents"])}">{links}</nav></aside>
<div class="read">{sections}</div>
</div>"""
    return document(page, s["features.meta.title"], s["features.meta.description"], body)



def not_found_page() -> str:
    en, zh = LANGS["en"].strings, LANGS["zh-CN"].strings
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="robots" content="noindex">
<title>{attr(en["notfound.title"])} | AltRaw</title>
<!-- Root-relative URLs: this page is served for missing paths at any depth. -->
<link rel="icon" href="/assets/icon-32.png" type="image/png" sizes="32x32">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="bar"><div class="bar__in"><a class="brand" href="/"><img src="/assets/icon-180.png" width="30" height="30" alt="">AltRaw</a></div></header>
<main id="main" class="not-found">
<section><h1>{inline(en["notfound.title"])}</h1><p>{inline(en["notfound.text"])}</p>
<p><a href="/">{inline(en["nav.home"])}</a> <a href="/features/">{inline(en["nav.features"])}</a> <a href="/download/">{inline(en["nav.download"])}</a></p></section>
<section lang="zh-CN"><h2>{inline(zh["notfound.title"])}</h2><p>{inline(zh["notfound.text"])}</p>
<p><a href="/zh-cn/">{inline(zh["nav.home"])}</a> <a href="/zh-cn/features/">{inline(zh["nav.features"])}</a> <a href="/zh-cn/download/">{inline(zh["nav.download"])}</a></p></section>
</main>
</body>
</html>
"""


# --------------------------------------------------------------------------- text files

def sitemap() -> str:
    urls = []
    for kind in KINDS:
        for code in ("en", "zh-CN"):
            page = Page(LANGS[code], kind)
            links = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{Page(LANGS[c], kind).url}"/>' for c in ("en", "zh-CN"))
            links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{Page(LANGS["en"], kind).url}"/>'
            urls.append(f"  <url>\n    <loc>{page.url}</loc>\n    <lastmod>{UPDATED}</lastmod>{links}\n  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def features_markdown(lang: Lang) -> str:
    s = lang.strings
    out = [f"# {plain(s['features.meta.title'])}", "", plain(s["features.summary"]), "",
           f"Source: {Page(lang, 'features').url}", ""]
    for x in lang.sections:
        out += [f"## {fill(x.title)}", ""]
        if x.lead:
            out += [fill(x.lead), ""]
        out += [f"- **{fill(term)}**{f' ({since})' if since else ''}: {fill(text)}" for term, since, text in x.rows]
        out.append("")
    return "\n".join(out).replace(Page(lang, "features").rel("/assets/"), ORIGIN + "/assets/")


def preview_txt() -> str:
    if not PREVIEW:
        return ""
    v, d = PREVIEW["version"], PREVIEW["download"]
    return f"""
## Preview

AltRaw {v} Preview, published on {PREVIEW["date"]}, is an early build for testing. It is not offered through the in-app update, and {VERSION} is still the stable version.

- [Windows installer]({d['windows']}): {v} Preview, .exe
- [macOS installer]({d['mac']}): {v} Preview, .dmg for Apple Silicon
- [Linux AppImage]({d['linux']}): {v} Preview, x86_64
- [Release notes and SHA-256 checksums]({PREVIEW['notes']})
"""


def hotfix_txt() -> str:
    if not HOTFIX:
        return ""
    return (f"- [Windows installer, AMD GPU Hotfix]({HOTFIX['download']}): AltRaw 0.3.8 build 3017"
            f" for AMD GPUs, .exe, SHA-256 {HOTFIX['sha256']}\n")


def llms_txt() -> str:
    s = LANGS["en"].strings
    return f"""# AltRaw

> {plain(s["home.meta.description"])} Current version: {VERSION}, released on {RELEASE_DATE}. License: Apache-2.0.

AltRaw runs on Windows 10 or 11 (x64), on Apple Silicon Macs with macOS 13.3 or later, and on x86_64 Linux (experimental AppImage). All three render with Vulkan 1.3. For a GPU without Vulkan 1.3, use the 0.3.8 Preview, the last version with CUDA, OpenCL, and Metal: {LEGACY}

## Download

- [Windows installer]({DOWNLOAD['windows']}): AltRaw {VERSION}, .exe
{hotfix_txt()}- [macOS installer]({DOWNLOAD['mac']}): AltRaw {VERSION}, .dmg for Apple Silicon
- [Linux AppImage]({DOWNLOAD['linux']}): AltRaw {VERSION}, x86_64, experimental, SHA-256 {SHA256['linux']}
- [SHA-256 checksums for Windows]({CHECKSUMS['windows']})
- [SHA-256 checksums for macOS]({CHECKSUMS['mac']})
- [Release notes and older versions]({RELEASES})
- [All downloads]({ORIGIN}/download/)
{preview_txt()}
## Documentation

- [Feature list]({ORIGIN}/features/): all features of the current version
- [Feature list as Markdown]({ORIGIN}/llms-full.txt)
- [User guide]({LANGS['en'].docs})
- [alcedo-cli command reference]({CLI_REFERENCE}): commands for scripts and AI agents

## Source code

- [GitHub repository]({REPO})
- [License: Apache-2.0]({LICENSE})

## Optional

- [Chinese website]({ORIGIN}/zh-cn/)
- [Chinese feature list as Markdown]({ORIGIN}/zh-cn/llms-full.txt)
"""


# --------------------------------------------------------------------------- main

def outputs() -> dict[Path, str]:
    for lang in LANGS.values():
        parse_copy(lang)
    files: dict[Path, str] = {}
    layouts = [[(x.id, list(x.media)) for x in lang.sections] for lang in LANGS.values()]
    if layouts[0] != layouts[1]:
        raise SystemExit("Feature sections and media positions must match in both languages")
    for lang in LANGS.values():
        files[Page(lang, "home").file] = home_page(Page(lang, "home"))
        files[Page(lang, "features").file] = features_page(Page(lang, "features"))
        files[Page(lang, "download").file] = download_page(Page(lang, "download"))
    files[SITE / "404.html"] = not_found_page()
    files[SITE / "sitemap.xml"] = sitemap()
    files[SITE / "llms.txt"] = llms_txt()
    files[SITE / "llms-full.txt"] = features_markdown(LANGS["en"])
    files[SITE / "zh-cn" / "llms-full.txt"] = features_markdown(LANGS["zh-CN"])
    return files


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for path, text in outputs().items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current == text:
            continue
        if check:
            stale.append(path.relative_to(SITE).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {path.relative_to(ROOT).as_posix()}")
    if stale:
        print("out of date with copy/ (run python scripts/build_pages.py): " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
