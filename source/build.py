"""Builds EaseCube.echin.net: one folder per language (en at the root), five pages each, from <lang>.json."""
import html, json, os, sys

SITE = sys.argv[1]
LANGS = [("en", "English"), ("zh-Hant", "繁體中文"), ("zh-Hans", "简体中文"), ("ja", "日本語"), ("ko", "한국어"), ("es", "Español"), ("pt-BR", "Português (Brasil)")]
PAGES = ["index", "updates", "support", "privacy", "terms"]
APP_STORE = "https://apps.apple.com/app/id6834292597"


def prefix(lang):
    return "" if lang == "en" else f"{lang}/"


def root(lang):
    return "" if lang == "en" else "../"


def nav(t, lang, page):
    links = "".join(
        f'\n      <a href="{p}.html"{" aria-current=\"page\"" if p == page else ""}>{t["nav"][p]}</a>' for p in ["updates", "support", "privacy", "terms"]
    )
    options = "".join(
        f'\n          <option value="{root(lang)}{prefix(code)}{page}.html"{" selected" if code == lang else ""} lang="{code}">{name}</option>'
        for code, name in LANGS
    )
    return f'''    <nav>
      <a class="brand" href="index.html"
        ><img src="{root(lang)}icon.png" alt="" />EaseCube</a
      >{links}
      <label class="language">
        <span class="visually-hidden">{t["language"]}</span>
        <select onchange="location.href = this.value">{options}
        </select>
      </label>
    </nav>'''


def footer(t):
    return f'''    <footer>
      <a href="support.html">{t["nav"]["support"]}</a><a href="privacy.html">{t["footer"]["privacy"]}</a
      ><a href="terms.html">{t["footer"]["terms"]}</a>
    </footer>'''


def head(t, lang, page, title, description=None):
    alternates = "".join(
        f'\n    <link rel="alternate" hreflang="{code}" href="https://easecube.echin.net/{prefix(code)}{page}.html" />' for code, _ in LANGS
    )
    meta = f'\n    <meta name="description" content="{html.escape(description)}" />' if description else ""
    script = f'\n    <script src="{root(lang)}script.js" defer></script>' if page == "index" else ""
    return f'''<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{html.escape(title)}</title>{meta}
    <link rel="icon" href="{root(lang)}favicon.png" />
    <link rel="stylesheet" href="{root(lang)}style.css" />{alternates}
    <link rel="alternate" hreflang="x-default" href="https://easecube.echin.net/{page}.html" />{script}
  </head>'''


def gallery(t, lang):
    shots = t["screenshots"]
    out = []
    tabs = "".join(
        f'''
        <button type="button" role="tab" id="{device}-tab" data-device="{device}" aria-controls="{device}-gallery">{label}</button>'''
        for device, label in [("iphone", "iPhone"), ("ipad", "iPad"), ("mac", "Mac")]
    )
    out.append(f'      <div class="device-tabs" role="tablist" aria-label="{t["device"]}" hidden>{tabs}\n      </div>')
    for device, label in [("iphone", "iPhone"), ("ipad", "iPad"), ("mac", "Mac")]:
        figures = "".join(
            f'''
        <figure>
          <picture>
            <source srcset="{root(lang)}screenshots/{device}-{name}-dark.jpg" media="(prefers-color-scheme: dark)" />
            <img src="{root(lang)}screenshots/{device}-{name}-light.jpg" alt="{html.escape(f"EaseCube {label}: {caption}")}" loading="lazy" />
          </picture>
          <figcaption>{html.escape(caption)}</figcaption>
        </figure>'''
            for name, caption in shots
        )
        out.append(f'''      <h3 class="device-heading" id="{device}-heading">{label}</h3>
      <div class="gallery" data-device="{device}" id="{device}-gallery" role="tabpanel" aria-labelledby="{device}-tab">{figures}
      </div>''')
    return "\n".join(out)


def blocks(items):
    """Content blocks: ["h2", text], ["p", html], ["ul", [html…]], ["ol", [html…]], ["h3", text]."""
    out = []
    for kind, value in items:
        if kind in ("ul", "ol"):
            lis = "".join(f"\n        <li>{v}</li>" for v in value)
            out.append(f"      <{kind}>{lis}\n      </{kind}>")
        else:
            out.append(f"      <{kind}>{value}</{kind}>")
    return "\n\n".join(out)


def index(t, lang):
    features = "".join(
        f'''
        <li>
          <h3>{html.escape(title)}</h3>
          <p>{text}</p>
        </li>'''
        for title, text in t["features"]
    )
    badge = f'<p><a class="store" href="{APP_STORE}">{t["store"]}</a></p>'
    return f'''{head(t, lang, "index", t["title"], t["description"])}
  <body>
{nav(t, lang, "index")}
    <main class="wide">
      <div class="hero">
        <img src="{root(lang)}icon.png" alt="{html.escape(t["iconAlt"])}" />
        <div>
          <h1>EaseCube</h1>
          <p>{t["tagline"]}</p>
        </div>
      </div>

      <p>{t["intro"]}</p>
      {badge}

      <h2>{t["screenshotsHeading"]}</h2>
{gallery(t, lang)}

      <h2>{t["featuresHeading"]}</h2>
      <ul class="features">{features}
      </ul>

      <h2>EaseCube Pro</h2>
      <p>{t["pro"]}</p>
    </main>
{footer(t)}

    <dialog class="viewer" aria-label="{t["viewer"]}">
      <button type="button" aria-label="{t["close"]}">×</button>
      <img alt="" />
      <p></p>
    </dialog>
  </body>
</html>
'''


def page(t, lang, name):
    p = t[name]
    updated = f'\n      <p class="updated">{p["updated"]}</p>' if "updated" in p else ""
    return f'''{head(t, lang, name, p["title"])}
  <body>
{nav(t, lang, name)}
    <main>
      <h1>{p["heading"]}</h1>{updated}

{blocks(p["blocks"])}
    </main>
{footer(t)}
  </body>
</html>
'''


for code, _ in LANGS:
    t = json.load(open(os.path.join(SITE, "source", f"{code}.json"), encoding="utf8"))
    folder = os.path.join(SITE, prefix(code))
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, "index.html"), "w", encoding="utf8").write(index(t, code))
    for name in PAGES[1:]:
        open(os.path.join(folder, f"{name}.html"), "w", encoding="utf8").write(page(t, code, name))
print("built", len(LANGS), "languages")
