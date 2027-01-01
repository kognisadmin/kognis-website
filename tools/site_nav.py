"""The site's shared navigation: the header, the menu each product shows on
every one of its pages, and the footer. Used by build_site.py.

Every product has the same five items in the same order, so a visitor who
knows one product's menu knows them all. Change MENU to change all of them."""
from siem_pages import SHORT, svg
from tune_page import BUTTON as TUNE_BUTTON, STATUS as TUNE_STATUS
import demo_page as demo
import fabric_page as fabric

MENU = ("Overview", "How it works", "Features", "Pricing", "FAQ")

# name, status, tone, one line, links in MENU order, (button, link), other pages of the product
PRODUCTS = [
    # The flagship comes first (GCS, 2026-12-31).
    ("Kognis AI Fabric", f"Flagship, {fabric.STATUS[0].lower() + fabric.STATUS[1:]}", "pro", "Say what to catch. It becomes a tested rule.",
     tuple(p[0] for p in fabric.PAGES), fabric.BUTTON, ()),
    ("Kognis Analyst", "Available now", "now", "The AI SOC analyst that works inside your SIEM and EDR.",
     ("soc-analyst.html", "how-it-works.html", "analyst-features.html", "pricing.html", "analyst-faq.html"),
     ("Download free", "download.html"), ("get-started.html",)),
    ("Kognis SIEM", f"Launches {SHORT}", "pro", "The AI-native SIEM that investigates for you.",
     ("siem.html", "siem-how-it-works.html", "siem-features.html", "siem-pricing.html", "siem-faq.html"),
     ("Join the launch list", "siem.html#launch"), ()),
    ("Kognis Tune", TUNE_STATUS, "later", "AI detection engineering that quietens noisy rules.",
     ("tune.html", "tune-how-it-works.html", "tune-features.html", "tune-pricing.html", "tune-faq.html"),
     TUNE_BUTTON, ()),
]

RESOURCES = [
    ("guides.html", "Guides", "Plain answers about AI SOC, SIEM and detection rules."),
    ("3am-test.html", "The 3 am test", "Five questions that show when you would notice an attack."),
    ("get-started.html", "Get started", "Bring in Kognis Analyst in three stages."),
]

LINKS = ([("demo.html", "Live demo")] if demo.ON else []) + [("security.html", "Security"), ("partners.html", "Partners"), ("contact.html", "Contact")]

CHEV = svg('<path d="M6 9l6 6 6-6"/>', "site-nav__chev")


def owner(fname):
    """The product a page belongs to, or None."""
    return next((p for p in PRODUCTS if fname in p[4] or fname == p[5][1] or fname in p[6]), None)


def parent(fname):
    """(name, page) of the product above this page, for breadcrumbs."""
    p = owner(fname)
    return (p[0], p[4][0]) if p and p[4][0] != fname else None


def _cur(href, active):
    return ' aria-current="page"' if href == active else ""


def header_nav(active, cta):
    cols = "\n".join(f"""              <section class="mega__col">
                <p class="mega__status when when--{tone}">{status}</p>
                <a class="mega__name" href="{links[0]}"{_cur(links[0], active)}>{name}</a>
                <p class="mega__text">{text}</p>
                <ul>
{chr(10).join(f'                  <li><a href="{h}"{_cur(h, active)}>{t}</a></li>' for t, h in list(zip(MENU, links))[1:])}
                </ul>
              </section>""" for name, status, tone, text, links, _, _ in PRODUCTS)
    res = "\n".join(f'                <li><a href="{h}"{_cur(h, active)}><strong>{t}</strong> <span>{d}</span></a></li>' for h, t, d in RESOURCES)
    on = " is-active" if owner(active) else ""
    on_r = " is-active" if active in [r[0] for r in RESOURCES] and not owner(active) else ""
    item = lambda h, t: f'          <li><a href="{h}"{_cur(h, active)}>{t}</a></li>'
    return f"""<nav class="site-nav" id="site-nav" aria-label="Primary">
        <ul class="site-nav__list">
          <li class="site-nav__item">
            <button class="site-nav__btn{on}" type="button" aria-expanded="false" aria-controls="menu-products">Products {CHEV}</button>
            <div class="mega" id="menu-products">
{cols}
            </div>
          </li>
{item(*LINKS[0])}
          <li class="site-nav__item">
            <button class="site-nav__btn{on_r}" type="button" aria-expanded="false" aria-controls="menu-resources">Resources {CHEV}</button>
            <div class="mega mega--small" id="menu-resources">
              <ul>
{res}
              </ul>
            </div>
          </li>
{chr(10).join(item(*x) for x in LINKS[1:])}
          <li class="site-nav__cta-item"><a class="site-nav__cta" href="download.html"{_cur("download.html", active)}>{cta}</a></li>
        </ul>
      </nav>"""


def subnav(fname):
    p = owner(fname)
    if not p:
        return ""
    name, _, _, _, links, (label, href), _ = p
    items = "\n".join(f'        <li><a href="{h}"{_cur(h, fname)}>{t}</a></li>' for t, h in zip(MENU, links))
    if demo.link_for(links[0]):
        items += f'\n        <li><a href="{demo.link_for(links[0])}">Live demo</a></li>'
    return (f'<!-- ==== PRODUCT NAV ==== -->\n  <nav class="subnav" aria-label="{name}">\n    <div class="container subnav__inner">\n'
            f'      <a class="subnav__name" href="{links[0]}">{name}</a>\n      <ul>\n{items}\n      </ul>\n'
            f'      <a class="subnav__cta" href="{href}"{_cur(href, fname)}>{label}</a>\n'
            f'    </div>\n  </nav>\n  <!-- ==== /PRODUCT NAV ==== -->\n\n  ')


def footer_nav():
    cols = [(p[0], list(zip(MENU, p[4])) + [p[5]]) for p in PRODUCTS]
    cols += [("Resources", [("Guides", "guides.html"), ("What is an AI SOC analyst?", "what-is-an-ai-soc-analyst.html"),
                            ("What is an AI-native SIEM?", "what-is-an-ai-native-siem.html"), ("The 3 am test", "3am-test.html"), ("Get started", "get-started.html")]),
             ("Company", ([("Live demo", "demo.html")] if demo.ON else []) + [("Security and trust", "security.html"), ("Partners", "partners.html"), ("Contact", "contact.html"), ("Privacy", "privacy.html"),
                          ("GitHub", "https://github.com/kognisadmin/kognis-community")])]
    html = "\n".join(f"""          <section>
            <h2>{t}</h2>
            <ul>
{chr(10).join(f'              <li><a href="{h}">{n}</a></li>' for n, h in links)}
            </ul>
          </section>""" for t, links in cols)
    return f"""<nav class="site-footer__nav" aria-label="Footer">
{html}
      </nav>"""
