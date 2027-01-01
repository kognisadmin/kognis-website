"""Regenerate the download-dependent parts of the Kognis static site.

Usage:  python3 tools/build_site.py src            (from the repo root)

To switch the free download ON once Kognis Community is ready, set
DOWNLOAD_ENABLED = True below, run the script, review, commit and push.
Every edit here is idempotent: running it twice gives the same result.
Shared header/footer, index.html, siem.html, partners.html, pricing.html, download.html,
404.html, sitemap.xml and robots.txt are (re)generated; soc-analyst/get-started/contact are patched in place."""
import json
import re, sys, pathlib

import guides  # guides.html and one page per guide
import home_page as home  # the brand home page
import night_page as night  # the 3 am test
import fabric_page as fabric
import tune_page as tune
import demo_page as demo  # sign-up for the product demos
import site_nav  # header, product menus and footer
import product_pages as prod  # Kognis Analyst features and FAQ, security page
import siem_pages as siem  # Kognis SIEM and partner pages; the launch date lives there

# ---- The one switch ---------------------------------------------------------
DOWNLOAD_ENABLED = True

# Umami Cloud website ID (cookie-less analytics). Empty = no analytics script
# on the site and the privacy page says so. Paste the ID from
# cloud.umami.is > Settings > Websites, run the script, commit and push.
ANALYTICS_WEBSITE_ID = ""

# Latest Kognis Community release, served at /version.json for the app's
# update check. Bump with each release. Not in the sitemap.
COMMUNITY_VERSION = "0.1.0"

# Ownership codes from Google Search Console and Bing Webmaster Tools (the
# "HTML tag" method: paste only the content value). Empty = no tag.
GOOGLE_SITE_VERIFICATION = ""
BING_SITE_VERIFICATION = ""

# Tells Bing and other IndexNow search engines about new pages. The key is
# public by design. After a deploy, run: python3 tools/indexnow.py src
INDEXNOW_KEY = "7c1e5b0d94a84f3e9a62d8f0b35c17ae"

# Date of the last content change, shown to search engines in sitemap.xml.
LASTMOD = "2027-01-01"
# -----------------------------------------------------------------------------

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "src")
ON = DOWNLOAD_ENABLED
NOTIFY = "mailto:admin@getkognis.com?subject=Notify%20me%20when%20Kognis%20Community%20is%20available"
NAV_CTA = "Download free" if ON else "Free edition"
DOMAIN = "https://getkognis.com"
EMAIL = "admin@getkognis.com"
# Offices, from GCS. The footer, the contact page and the search data read this list.
# name, street, last line, and for search: city, region, postal code, country
OFFICES = [
    ("USA", "5005 W Royal Ln #219", "Irving, TX 75063", "Irving", "TX", "75063", "US"),
    ("Dubai", "MF-025, Golf Park Building", "Al Garhoud, Dubai, UAE", "Dubai", "", "", "AE"),
    ("Toronto", "55 Chevron Crescent", "Toronto, ON M1K 3N6, Canada", "Toronto", "ON", "M1K 3N6", "CA"),
    ("Singapore", "#10-07, Hengda Building", "137 Cecil Street, Singapore 069537", "Singapore", "", "069537", "SG"),
]


def office_list(cls):
    items = "\n".join(f"          <li><strong>{n}</strong><address>{a}<br>{b}</address></li>" for n, a, b, *_ in OFFICES)
    return f'<ul class="{cls}" aria-label="Offices">\n{items}\n        </ul>'


def office_ld():
    out = []
    for _, street, last, city, region, code, country in OFFICES:
        d = {"@type": "PostalAddress", "streetAddress": street, "addressLocality": city, "addressRegion": region, "postalCode": code, "addressCountry": country}
        if country == "SG":
            d["streetAddress"] = street + ", 137 Cecil Street"
        if country == "AE":
            d["streetAddress"] = street + ", Al Garhoud"
        out.append({k: v for k, v in d.items() if v})
    return json.dumps(out, separators=(",", ":"))
RELEASES = "https://github.com/kognisadmin/kognis-community/releases/latest"
ZIP_URL = RELEASES + "/download/Kognis-Community.zip"  # one zip for Mac, Windows, Linux
REPO = "https://github.com/kognisadmin/kognis-community"
ARROW = '<svg class="btn__arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DL_ICON = '<svg class="btn__arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'

FOOTER_META = f"""<div class="site-footer__meta">
        <p>&copy; 2026 Kognis</p>
        <p>Licensing: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>"""


def fix_shell(html, fname):
    html = re.sub(r'<nav class="site-nav".*?</nav>', lambda m: site_nav.header_nav(fname, NAV_CTA), html, flags=re.S)
    html = re.sub(r'<nav [^>]*aria-label="Footer">.*?</nav>', lambda m: site_nav.footer_nav(), html, flags=re.S)
    html = re.sub(r'(<p class="site-footer__tagline">).*?(</p>)', lambda m: m.group(1) + home.TAGLINE + m.group(2), html, flags=re.S)
    html = re.sub(r'<ul class="site-footer__offices".*?</ul>\s*', "", html, flags=re.S)
    html = re.sub(r'<div class="site-footer__meta">.*?</div>', lambda m: office_list("site-footer__offices") + "\n\n      " + FOOTER_META, html, flags=re.S)
    html = re.sub(r'<ul class="offices".*?</ul>', lambda m: office_list("offices"), html, flags=re.S)
    html = re.sub(r'<!-- ==== ANNOUNCEMENT ==== -->.*?<!-- ==== /ANNOUNCEMENT ==== -->\n\n  ', "", html, flags=re.S)
    html = html.replace("<!-- ==== SHARED HEADER", siem.ANNOUNCE + "\n\n  <!-- ==== SHARED HEADER", 1)
    html = re.sub(r'<!-- ==== PRODUCT NAV ==== -->.*?<!-- ==== /PRODUCT NAV ==== -->\n\n  ', "", html, flags=re.S)
    html = html.replace('<main id="main">', site_nav.subnav(fname) + '<main id="main">', 1)
    html = html.replace("https://www.kognis.example", DOMAIN)
    html = re.sub(r'\s*<!-- Canonical & indexing \(G1\)\. Absolute URLs use the placeholder domain;\s*find-replace https://www\.kognis\.example at deploy\. -->',
                  "\n  <!-- Canonical & indexing (G1) -->", html)
    html = html.replace("<!-- Canonical & indexing (G1). Absolute URLs use the placeholder domain;\n       find-replace " + DOMAIN + " at deploy. -->", "<!-- Canonical & indexing (G1) -->")
    return html


ORG = (f'{{"@type":"Organization","@id":"{DOMAIN}/#org","name":"Kognis","url":"{DOMAIN}/",'
       f'"logo":"{DOMAIN}/assets/img/logo.svg","description":"Kognis builds AI security products: an AI SOC analyst, an AI-native SIEM and an AI detection engineering platform.","email":"{EMAIL}",'
       f'"address":{office_ld()},'
       f'"sameAs":["https://github.com/kognisadmin"],'
       f'"contactPoint":{{"@type":"ContactPoint","contactType":"sales","email":"{EMAIL}","availableLanguage":"English"}}}}')


def crumbs(name, f):
    above = site_nav.parent(f)
    trail = [("Home", "")] + ([above] if above else []) + [(name, f)]
    return ('{"@type":"BreadcrumbList","itemListElement":['
            + ",".join(f'{{"@type":"ListItem","position":{i},"name":"{n}","item":"{DOMAIN}/{p}"}}' for i, (n, p) in enumerate(trail, 1)) + "]}")


def head_from(template, title, desc, fname, ogdesc, jsonld):
    """Reuse index.html's <head> (fonts, theme bootstrap, css) with new meta."""
    h = template
    url = f"{DOMAIN}/{fname}"
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", h)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h)
    h = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">', h)
    h = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title}">', h)
    h = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{ogdesc}">', h)
    h = re.sub(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">', h)
    h = re.sub(r'<meta name="twitter:title" content=".*?">', f'<meta name="twitter:title" content="{title}">', h)
    h = re.sub(r'<meta name="twitter:description" content=".*?">', f'<meta name="twitter:description" content="{ogdesc}">', h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               '<script type="application/ld+json">\n  ' + jsonld + '\n  </script>', h, flags=re.S)
    return h


# ---------------------------------------------------------------- pages ----
OFFERS = [
    ("Kognis Community", "0", "Free self-hosted edition: AI triage, 2 connectors, 3 users, bring your own LLM key."),
    ("Kognis Pro", "750", "Self-serve plan: investigation, approve-to-act response, 5 connectors, 15 users, monthly reports."),
    ("Kognis Enterprise", "1650", "Auto-act with guardrails, unlimited connectors and users, SSO/SCIM, VPC or air-gapped deployment."),
    ("Kognis MSSP", "250", "Multi-tenant edition for managed security providers, per client tenant per month, minimum $1,500 a month."),
]


def offer_ld(name, price, desc):
    avail = "InStock" if (ON or price != "0") else "PreOrder"
    spec = ""
    if price != "0":
        spec = (f',"priceSpecification":{{"@type":"UnitPriceSpecification","price":"{price}",'
                f'"priceCurrency":"USD","unitText":"{"client tenant per month" if "MSSP" in name else "month"}",'
                f'"billingDuration":"P1M"}}')
    return (f'{{"@type":"Offer","name":"{name}","price":"{price}","priceCurrency":"USD",'
            f'"description":"{desc}","url":"{DOMAIN}/pricing.html","availability":"https://schema.org/{avail}"{spec}}}')


SOFTWARE = (f'{{"@type":"SoftwareApplication","@id":"{DOMAIN}/#software","name":"Kognis Analyst",'
            f'"applicationCategory":"SecurityApplication","applicationSubCategory":"AI SOC analyst",'
            f'"operatingSystem":"Windows 10/11, macOS (Docker Desktop), Linux (Docker)",'
            f'"url":"{DOMAIN}/soc-analyst.html",'
            + (f'"downloadUrl":"{ZIP_URL}","installUrl":"{DOMAIN}/download.html",' if ON else "")
            + f''
            f'"softwareRequirements":"Docker Desktop, 8 GB RAM, 10 GB disk",'
            f'"publisher":{{"@id":"{DOMAIN}/#org"}},'
            f'"description":"An AI SOC analyst that triages, investigates and resolves security alerts 24/7 inside your existing SIEM and EDR, with humans in command. Free Community edition; paid Pro, Enterprise and MSSP editions.",'
            f'"offers":{{"@type":"AggregateOffer","priceCurrency":"USD","lowPrice":"0","highPrice":"1650","offerCount":"4","offers":['
            + ",".join(offer_ld(*o) for o in OFFERS) + "]}}")

FAQ = [
    ("Is Kognis Community really free?",
     ("" if ON else "The first public release is coming soon. ") + "Yes. Kognis Community is free to download and use for your own security team, with no time limit and no credit card. It runs on your own computer or server with Docker, and you bring your own AI (LLM) API key."),
    ("What do I need to run it?",
     "A Mac or a Windows 10/11 PC (or a Linux server) with Docker Desktop, 8 GB of memory and 10 GB of free disk space. Download the zip, double-click Start Kognis, and it opens in your browser."),
    ("What does bring your own key (BYOK) mean?",
     "Kognis uses a large language model to reason about alerts. You connect your own model provider API key, so you pay that provider directly for usage and your data goes only where you choose. Every plan assumes BYOK, which is why prices are low. A Kognis-hosted model is available on paid plans at extra cost."),
    ("How do I buy a Pro, Enterprise or MSSP licence?",
     f"Email {EMAIL} with the plan you want and the number of connectors or client tenants. We reply with a licence key and an invoice. The key unlocks the paid features in the same install, so you keep your data and settings."),
    ("Are there per-user fees?",
     "No. Paid plans are priced per month, not per seat. Pro includes up to 15 users and Enterprise is unlimited. Extra connectors are $100 a month each."),
    ("Is there a discount for paying yearly?",
     "Yes. Annual prepay saves 10% on Pro, Enterprise and MSSP plans."),
    ("Does my data leave my network?",
     "Community and self-hosted paid editions run inside your own environment. Alerts go only to the LLM provider you configure. Enterprise can also run fully air-gapped with a self-hosted model."),
    ("What happens if a licence expires?",
     "Kognis never stops collecting alerts. If a paid licence lapses, it falls back to Community features until you renew, so your SOC is never blinded."),
]

FAQ_LD = ('{"@type":"FAQPage","mainEntity":['
          + ",".join(f'{{"@type":"Question","name":"{q}","acceptedAnswer":{{"@type":"Answer","text":"{a}"}}}}' for q, a in FAQ)
          + "]}")


def plan_card(tag, name, price, per, sub, items, btn_label, href, primary, note, featured=False):
    lis = "\n".join(f"            <li>{i}</li>" for i in items)
    tag_html = f'\n          <span class="plan__tag">{tag}</span>' if tag else ""
    cls = "plan plan--featured" if featured else "plan"
    bcls = "btn btn--primary" if primary else "btn btn--secondary"
    note_html = f'\n          <p class="plan__note">{note}</p>' if note else ""
    return f"""        <li class="{cls}" data-reveal>{tag_html}
          <h3 class="plan__name">{name}</h3>
          <p class="plan__price">{price}<span class="plan__per">{per}</span></p>
          <p class="plan__sub">{sub}</p>
          <ul class="plan__list">
{lis}
          </ul>
          <a class="{bcls}" href="{href}">{btn_label}</a>{note_html}
        </li>"""


def mailto(plan):
    return f"mailto:{EMAIL}?subject=Kognis%20{plan}%20licence"


PLANS = [
    plan_card("Free forever", "Community", "$0", "", "For one team trying AI triage on real alerts.",
              ["AI triage with confidence score and written rationale", "Recommend-only mode (Kognis never acts on its own)",
               "2 connectors: one SIEM and one EDR", "Up to 3 users, about 500 alerts a day",
               "Bring your own LLM key", "Runs on your own machine with Docker"],
              *(("Download free", "download.html", True, "No sign-up, no credit card") if ON
                else ("Get notified", "download.html", True, "Free download coming soon")), featured=True),
    plan_card("For teams", "Pro", "$750", "/month", "For SOC teams ready to let Kognis act, with approval.",
              ["Everything in Community", "Full investigation with correlated entities", "Approve-to-act response and containment",
               "5 connectors included", "Up to 15 users, about 5,000 alerts a day", "Monthly value reports, SSO, audit export",
               "Email support, next business day"],
              "Buy a Pro licence", mailto("Pro"), False, "Save 10% with annual prepay"),
    plan_card("For larger SOCs", "Enterprise", "$1,650", "/month", "For larger SOCs that need automation and control.",
              ["Everything in Pro", "Auto-act with guardrails per action class", "Unlimited connectors and users",
               "SSO, SCIM and custom roles", "Your VPC or air-gapped deployment", "Branded reports, audit retention controls",
               "SLA and a named contact"],
              "Buy an Enterprise licence", mailto("Enterprise"), False, "Save 10% with annual prepay"),
    plan_card("For providers", "MSSP", "$250", "/client/month", "For managed security providers. Minimum $1,500 a month.",
              ["Everything in Enterprise", "Multi-tenant parent and child tenants", "Per-client isolation and reporting",
               "Add clients as you grow", "Invoice billing"],
              "Talk to us about MSSP", mailto("MSSP"), False, "Minimum $1,500/month"),
]

COMPARE_ROWS = [
    ("AI triage with confidence and rationale", "Yes", "Yes", "Yes", "Yes"),
    ("Autonomy", "Recommend only", "Approve to act", "Auto-act with guardrails", "Auto-act with guardrails"),
    ("Investigation (correlated entities)", "&mdash;", "Yes", "Yes", "Yes"),
    ("Containment and write-back to SIEM/EDR", "&mdash;", "Approval required", "Yes", "Yes"),
    ("Connectors", "2", "5 included, then $100/mo each", "Unlimited", "Unlimited"),
    ("Alert volume", "~500 a day", "~5,000 a day", "By contract", "By contract"),
    ("Users", "Up to 3", "Up to 15", "Unlimited", "Unlimited"),
    ("LLM", "Your own key", "Your own key or hosted (extra)", "Own key, hosted or self-hosted", "Own key, hosted or self-hosted"),
    ("Shadow-mode agreement report", "One-off", "Ongoing", "Ongoing with exports", "Ongoing with exports"),
    ("Value and ROI reports", "&mdash;", "Monthly", "Monthly, branded", "Per client, branded"),
    ("Access control", "Basic roles", "SSO", "SSO, SCIM, custom roles", "SSO, SCIM, custom roles"),
    ("Tamper-evident audit trail", "View", "Export", "Export and retention", "Export and retention"),
    ("Multi-tenancy", "&mdash;", "&mdash;", "&mdash;", "Yes"),
    ("Deployment", "Docker on your machine", "Docker or Kognis cloud", "Cloud, your VPC, air-gapped", "Cloud, your VPC, air-gapped"),
    ("Support", "GitHub community", "Email, next business day", "SLA, named contact", "SLA, named contact"),
]


def compare_table():
    rows = "\n".join(
        f'            <tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>"
        for r in COMPARE_ROWS)
    return f"""        <div class="table-wrap">
          <table class="compare">
            <caption>All prices in US dollars, billed monthly. Limits are starting points and may change as we learn from real usage.</caption>
            <thead>
              <tr><th scope="col">Feature</th><th scope="col">Community</th><th scope="col">Pro</th><th scope="col">Enterprise</th><th scope="col">MSSP</th></tr>
            </thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>"""


def faq_html():
    return "\n".join(f"""          <details>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>""" for q, a in FAQ)


PRICING_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="pricing-title">
      <div class="page__head">
        <span class="eyebrow">Kognis Analyst pricing</span>
        <h1 id="pricing-title">Start free. Pay only when Kognis earns it.</h1>
        <p class="lede">Kognis Community is free to download and run on your own alerts. Paid editions add investigation, response and team controls, at a price lean SOC teams can afford. No per-seat fees.</p>
      </div>

      <h2 class="sr-only">Editions</h2>
      <ul class="plans">
{chr(10).join(PLANS)}
      </ul>
      <p class="pricing-note">Prices assume you bring your own LLM API key (BYOK), so you pay your model provider directly for AI usage. A Kognis-hosted model is available on paid plans at usage cost. Extra connectors on Pro are $100 a month each.</p>
{siem.PRICING_NOTE}
    </section>

    <section class="section section--alt" aria-labelledby="compare-title">
      <div class="container">
        <div class="section__head">
          <span class="eyebrow">Compare editions</span>
          <h2 class="section__title" id="compare-title">What each edition includes</h2>
        </div>
{compare_table()}
      </div>
    </section>

    <section class="section" aria-labelledby="faq-title">
      <div class="container">
        <div class="section__head">
          <span class="eyebrow">FAQ</span>
          <h2 class="section__title" id="faq-title">Questions about editions and licences</h2>
        </div>
        <div class="faq">
{faq_html()}
        </div>

        <div class="cta-panel license-box">
          <h2 class="cta-panel__title">Buying a licence</h2>
          <p class="cta-panel__text">Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the edition you want. You get a licence key that unlocks paid features in the install you already run, so nothing needs reinstalling.</p>
          <div class="hero__actions" style="justify-content:center">
            <a class="btn btn--primary btn--lg" href="mailto:{EMAIL}?subject=Kognis%20licence">Email for a licence {ARROW}</a>
            {'<a class="btn btn--secondary btn--lg" href="download.html">Download Community free</a>' if ON else f'<a class="btn btn--secondary btn--lg" href="{NOTIFY}">Notify me about Community</a>'}
          </div>
        </div>
      </div>
    </section>
  </main>"""

DL_EYEBROW = "Free download" if ON else "Free edition &middot; coming soon"
DL_H1 = "Download Kognis Analyst Community" if ON else "Kognis Community, free and coming soon"
DL_STEP2 = (f'Click <a href="{ZIP_URL}">Download</a> to save <span class="inline-code">Kognis-Community.zip</span>' if ON else "Download")
DL_HERO = (f"""        <div class="download-hero">
          <a class="btn btn--primary btn--lg" href="{ZIP_URL}">Download for Mac, Windows or Linux {DL_ICON}</a>
          <a class="btn btn--secondary btn--lg" href="{REPO}" rel="noopener">View on GitHub</a>
        </div>
        <p class="download-meta">One small file, <strong>Kognis-Community.zip</strong>, for every computer. Needs Docker Desktop, 8 GB memory and 10 GB disk. <a href="{RELEASES}" rel="noopener">Release notes</a></p>""" if ON else f"""        <p class="download-meta"><strong>The free download is coming soon.</strong> We are finishing the first public release and will open downloads once it is fully ready. Ask to be told the day it goes live.</p>
        <div class="download-hero">
          <a class="btn btn--primary btn--lg" href="{NOTIFY}">Notify me when it's ready {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="pricing.html">Compare editions</a>
        </div>
        <p class="download-meta">Installing will take three steps on Mac, Windows or Linux. Needs Docker Desktop, 8 GB memory and 10 GB disk.</p>""")

DOWNLOAD_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="download-title">
      <div class="page__head">
        <span class="eyebrow">{DL_EYEBROW}</span>
        <h1 id="download-title">{DL_H1}</h1>
        <p class="lede">Kognis Analyst is the AI SOC analyst that runs on your own computer, and the Community edition is free. Your alerts stay with you. No sign-up, no credit card.</p>
{DL_HERO}
      </div>

      <ol class="steps">
        <li class="steps__item" data-reveal>
          <h2 class="steps__title">Install Docker Desktop (free)</h2>
          <p class="steps__text">Kognis runs inside Docker Desktop. Download it for <a href="https://docs.docker.com/desktop/setup/install/mac-install/" rel="noopener">Mac</a> or <a href="https://docs.docker.com/desktop/setup/install/windows-install/" rel="noopener">Windows</a>, install it like any other app, and open it once. On Linux, install <a href="https://docs.docker.com/engine/install/" rel="noopener">Docker Engine</a> with the compose plugin, or Docker Desktop.</p>
        </li>
        <li class="steps__item" data-reveal>
          <h2 class="steps__title">Download and unzip Kognis</h2>
          <p class="steps__text">{DL_STEP2}, get <span class="inline-code">Kognis-Community.zip</span> from the latest release, and unzip it anywhere, for example in your Documents folder.</p>
        </li>
        <li class="steps__item" data-reveal>
          <h2 class="steps__title">Double-click Start Kognis</h2>
          <p class="steps__text">On Mac, open <span class="inline-code">Start Kognis.command</span>. On Windows, open <span class="inline-code">Start Kognis.bat</span>. On Linux, run <span class="inline-code">sh "Start Kognis.command"</span> in a terminal in the Kognis folder. The first start takes a few minutes, then Kognis opens in your browser (usually <span class="inline-code">http://localhost:8000</span>). Add your LLM key and connect one SIEM and one EDR.</p>
        </li>
      </ol>
    </section>

    <section class="section section--alt" aria-labelledby="included-title">
      <div class="container">
        <div class="section__head">
          <span class="eyebrow">What you get free</span>
          <h2 class="section__title" id="included-title">Real AI triage on your real alerts</h2>
        </div>
        <ul class="os-list">
          <li class="card" data-reveal>
            <h3>Triage every alert</h3>
            <p>Each alert gets a verdict, a confidence score and a written rationale, in recommend-only mode.</p>
          </li>
          <li class="card" data-reveal>
            <h3>Two connectors, three users</h3>
            <p>Connect one SIEM and one EDR, such as Splunk, Microsoft Sentinel, Elastic or CrowdStrike, for up to 3 analysts.</p>
          </li>
          <li class="card" data-reveal>
            <h3>Private by design</h3>
            <p>Kognis listens only on your own computer and sends alerts only to the LLM provider whose key you add.</p>
          </li>
        </ul>
        <p class="pricing-note">Need Kognis to act, more connectors, more users or support? <a href="pricing.html">Compare paid editions</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a> for a licence key. It unlocks paid features in the same install.</p>
      </div>
    </section>
  </main>"""

NOTFOUND_MAIN = """  <main id="main">
    <section class="page container">
      <div class="page__head">
        <span class="eyebrow">404</span>
        <h1>This page does not exist</h1>
        <p class="lede">The link may be old or mistyped. These pages will get you where you are going.</p>
        <div class="download-hero">
          <a class="btn btn--primary btn--lg" href="/download.html">Download Kognis free</a>
          <a class="btn btn--secondary btn--lg" href="/">Go to the home page</a>
        </div>
      </div>
    </section>
  </main>"""

AN = bool(ANALYTICS_WEBSITE_ID)
ANALYTICS_TAG = (f'  <!-- Analytics: Umami, cookie-less, no personal data. See /privacy.html -->\n'
                 f'  <script defer src="https://cloud.umami.is/script.js" data-website-id="{ANALYTICS_WEBSITE_ID}" '
                 f'data-domains="getkognis.com" data-do-not-track="true" data-exclude-search="true"></script>\n')

PRIVACY_ANALYTICS = ("""        <p>We count visits to this website with <a href="https://umami.is" rel="noopener">Umami</a>, a privacy-friendly analytics service. It <strong>does not use cookies</strong>, does not store your IP address, does not build a profile of you and does not follow you across other websites. We see only totals, such as how many people opened a page.</p>
        <p>For each page view Umami records the page address, the site that linked you here, your browser, operating system and device type, your screen size, your language and an approximate country. To tell repeat visits apart in a day it uses a one-way code built from your browser details and a secret that changes, so the code cannot be traced back to you.</p>
        <p>We also count clicks on the <strong>Download</strong>, <strong>Get the free edition</strong> and <strong>Notify me</strong> buttons, and note which page the click came from. This tells us how many people are interested in Kognis Community before we release it.</p>
        <p>If your browser sends a Do Not Track signal, nothing is counted at all. Analytics data is kept for up to 6 months.</p>""" if AN else
"""        <p>This website does not currently use any analytics, cookies or tracking scripts. If we add visit counting later, it will be cookie-less and this page will explain exactly what is counted before it starts.</p>""")

PRIVACY_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="privacy-title">
      <div class="page__head">
        <span class="eyebrow">Privacy</span>
        <h1 id="privacy-title">Privacy on getkognis.com</h1>
        <p class="lede">Short version: no cookies, no ads, no selling data, no sign-up{" except for the product demos" if demo.ON else ""}.{" We count visits in a way that cannot identify you." if AN else ""}</p>
      </div>
      <div class="prose">
        <h2>Visit and click counting</h2>
{PRIVACY_ANALYTICS}
        <h2>Cookies</h2>
        <p>This website sets no cookies. It stores one setting in your own browser, your light or dark theme choice, which never leaves your device.</p>
        <h2>Emails you send us</h2>
        <p>The contact, launch list, partner and 3 am test forms open your own email app, or Gmail or Outlook if you choose, with a message addressed to <a href="mailto:{EMAIL}">{EMAIL}</a>. Nothing is sent until you press Send there. We use your email only to reply to you or to tell you about the launch you asked about, and never share or sell it.</p>
        <p>Your answers to the 3 am test stay in your browser. They reach us only if you send them in an email.</p>
{demo.PRIVACY if demo.ON else ""}        <h2>Hosting</h2>
        <p>This website is hosted on GitHub Pages. Like any web host, GitHub may log technical details such as IP addresses to keep the service secure. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub Privacy Statement</a>.</p>
        <h2>The Kognis Community app</h2>
        <p>Kognis Community runs on your own computer. Your alerts, investigations and keys stay there, and alerts are sent only to the LLM provider whose key you add. The app never sends your alerts or keys to us.</p>
        <p>The app offers three optional choices in Settings. <strong>All three are unticked by default</strong>, nothing is sent for a choice that is unticked, and you can change them at any time.</p>
        <h3>Share anonymous usage</h3>
        <p>Once a day, each install sends one short report so we can see how many people use Kognis and how far they get with setup. It contains only:</p>
        <ul>
          <li>a random install ID made only for this report, not derived from you or your computer</li>
          <li>the app version and edition, for example 0.1.0 and community</li>
          <li>whether setup is finished, and yes or no for each setup step: AI model, SIEM, EDR and first alert</li>
          <li>days since install</li>
          <li>how many SIEM and EDR connections are switched on, and how many agents are paired</li>
          <li>how many alerts arrived in the last 24 hours (a number only, never the alerts)</li>
          <li>whether the AI model is local, cloud or none</li>
        </ul>
        <p>We store these with the date received, one row per install per day, and delete them automatically after 400 days.</p>
        <h3>Check for updates</h3>
        <p>Once a day the app downloads <a href="/version.json">getkognis.com/version.json</a> to tell you when a new release is out. The request carries no install ID or other identifier. As with any web request, the website host can see your IP address.</p>
        <h3>Email me Kognis news</h3>
        <p>When you tick this, the app sends your email address once, with the time you agreed. It is kept in a separate database that has no install ID and cannot be matched to usage reports, and it is never sent together with a usage report. If you untick it in Settings before it is sent, it is never sent. To remove an address we already have, email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will delete it. We keep email addresses until you ask us to remove them.</p>
        <h3>Confirming your email address</h3>
        <p>When you set up Kognis Community, you can confirm the admin email address, or choose <strong>Verify later</strong>. If you confirm, the app sends your address and a 6-digit code to the Kognis mail service, which emails the code to you from info@getkognis.com. The code expires after 15 minutes, and the app keeps only a scrambled (hashed) copy of it. Once you confirm, we send one welcome email. Replies to it go to info@getkognis.com.</p>
        <p>The mail service does not store your email address or your IP address. To enforce sending limits and stop abuse, it keeps daily counters keyed by a one-way keyed hash of your email address and of your network (for IPv6, the /64 prefix), and deletes them after two days. If an email is rejected, only the error code is logged, never the address. After a code is sent, the app keeps a signed token on your computer, valid for 7 days, that it uses to request the one welcome email. The emails are delivered through Titan, the email provider for getkognis.com, which may keep its own delivery records.</p>
        <p>Confirming your address does not sign you up for news. That is only the separate <strong>Email me Kognis news</strong> choice.</p>
        <h3>Where this data is kept</h3>
        <p>Usage reports and news sign-ups are stored with Cloudflare, a US company, in databases in the Asia-Pacific region. We do not store IP addresses or other request details with them. The mail service also runs on Cloudflare and works as described above.</p>
        <h2>Questions</h2>
        <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. Last updated 24 December 2026.</p>
      </div>
    </section>
  </main>"""

EVENT_TARGETS = [  # (href test, event name)
    (lambda h: h.startswith("https://github.com/kognisadmin/kognis-community/releases"), "Download file"),
    (lambda h: h.startswith("mailto:") and "Notify" in h, "Notify me"),
    (lambda h: h.lstrip("/") == "download.html", "Download button"),
]


def finish(html, fname):
    """Headings, page meta, then analytics script and click events. Idempotent;
    analytics is inert when AN is False."""
    # The small line above a headline names the page's subject, so it belongs
    # to the h1: search engines and screen readers then get both.
    if fname in EYEBROW_IN_H1:
        html = re.sub(r'<span class="eyebrow">([^<]*)</span>\s*<h1([^>]*)>', r'<h1\2><span class="eyebrow">\1<span class="sr-only">:</span></span> ', html, count=1)
    if fname in META:
        html = set_meta(html, *META[fname])
    # Let search and AI results show full snippets and large images.
    html = html.replace('content="index, follow">', 'content="index, follow, max-snippet:-1, max-image-preview:large">')
    html = re.sub(r'  <meta name="(google-site-verification|msvalidate\.01)"[^>]*>\n', "", html)
    if fname == "index.html":
        for name, code in (("google-site-verification", GOOGLE_SITE_VERIFICATION), ("msvalidate.01", BING_SITE_VERIFICATION)):
            if code:
                html = html.replace("</head>", f'  <meta name="{name}" content="{code}">\n</head>', 1)
    html = re.sub(r'  <!-- Analytics: Umami.*?</script>\n', "", html, flags=re.S)
    html = re.sub(r' data-umami-event(-[a-z]+)?="[^"]*"', "", html)
    if not AN:
        return html
    html = html.replace("</head>", ANALYTICS_TAG + "</head>", 1)
    page = fname.replace(".html", "")

    def tag(m):
        a, href = m.group(0), m.group(1)
        for test, name in EVENT_TARGETS:
            if test(href.replace("&amp;", "&")):
                return a[:-1] + f' data-umami-event="{name}" data-umami-event-page="{page}">'
        return a
    return re.sub(r'<a [^>]*href="([^"]+)"[^>]*>', tag, html)


# Title (up to about 60 characters) and description (up to about 158) for the
# pages that are patched in place or whose subject people search for by name.
EYEBROW_IN_H1 = {*(p[0] for p in fabric.PAGES), "tune.html", *(p[0] for p in tune.SUBPAGES), "index.html", "soc-analyst.html", "siem.html", "pricing.html", "partners.html", "how-it-works.html", "siem-how-it-works.html", "siem-features.html", "siem-pricing.html", "siem-faq.html", "analyst-features.html", "analyst-faq.html", "security.html"}
META = {
    "how-it-works.html": ("How an AI SOC Analyst Works, Step by Step | Kognis",
        "See how Kognis Analyst connects to your SIEM and EDR, investigates every alert, explains its verdict and keeps your team in control."),
    "get-started.html": ("Get Started with an AI SOC Analyst in Shadow Mode | Kognis",
        "Start Kognis in shadow mode. It investigates your real alerts without acting, so you can compare its verdicts with your team's before you rely on it."),
    "contact.html": ("Contact Kognis: Analyst, SIEM, Tune and Partners",
        "Ask Kognis about Kognis Analyst licences, the Kognis SIEM launch, Kognis Tune or becoming a partner. Write to admin@getkognis.com and a person replies."),
}


def set_meta(h, title, desc):
    for pat in (r"(<title>).*?(</title>)", r'(<meta property="og:title" content=").*?(">)', r'(<meta name="twitter:title" content=").*?(">)'):
        h = re.sub(pat, lambda m: m.group(1) + title + m.group(2), h, count=1)
    for pat in (r'(<meta name="description" content=").*?(">)', r'(<meta property="og:description" content=").*?(">)', r'(<meta name="twitter:description" content=").*?(">)'):
        h = re.sub(pat, lambda m: m.group(1) + desc + m.group(2), h, count=1)
    return h


def build_page(template, fname, title, desc, ogdesc, jsonld, main, robots="index, follow"):
    head_end = template.index("</head>")
    head = head_from(template[:head_end], title, desc, fname, ogdesc, jsonld)
    head = re.sub(r'<meta name="robots" content=".*?">', f'<meta name="robots" content="{robots}">', head)
    body = template[head_end:]
    body = re.sub(r"  <main id=\"main\">.*?</main>", lambda m: main, body, flags=re.S)
    return fix_shell(head + body, fname)


SOC_DESC_TAIL = ("Free Community edition. Pro adds investigation from $750 a month." if ON
                  else "Free Community edition coming soon; Pro from $750 a month.")

GS_CTA = f"""<div class="cta-panel">
        <h2 class="cta-panel__title">{"Start free in minutes" if ON else "Start free, soon"}</h2>
        <p class="cta-panel__text">{"Download Kognis Community, double-click Start, and it begins in shadow mode on your own alerts. No sign-up, no credit card, no sales call." if ON else "Kognis Community, the free edition, is almost ready. It will begin in shadow mode on your own alerts. Ask to be notified, or compare the paid editions now."}</p>
        <div class="hero__actions" style="justify-content:center">
          {f'<a class="btn btn--primary btn--lg" href="download.html">Download free {DL_ICON}</a>' if ON else f'<a class="btn btn--primary btn--lg" href="{NOTIFY}">Notify me {ARROW}</a>'}
          <a class="btn btn--secondary btn--lg" href="pricing.html">Compare paid editions</a>
        </div>
      </div>
    </section>"""

CONTACT_TRY = ('If you just want to try it, <a href="download.html">download Kognis Community free</a> and run it on your own alerts today.' if ON
               else 'The free <a href="download.html">Kognis Community</a> edition is coming soon. Paid editions are listed on the <a href="pricing.html">pricing page</a>.')


HOWTO = (''
    f'{{"@type":"HowTo","name":"Install Kognis Community","totalTime":"PT15M","step":['
    + '{"@type":"HowToStep","position":1,"name":"Install Docker Desktop","text":"Download and install Docker Desktop for Mac or Windows, then open it once."},'
    + '{"@type":"HowToStep","position":2,"name":"Download and unzip Kognis","text":"Download Kognis-Community.zip from getkognis.com and unzip it."},'
    + '{"@type":"HowToStep","position":3,"name":"Start Kognis","text":"Double-click Start Kognis (on Linux, run sh Start Kognis.command in the folder). Kognis opens in your browser, usually at http://localhost:8000."}]},\n    '
)


LLMS_ORDER = [
    (f"Kognis AI Fabric (flagship, {fabric.STATUS[0].lower() + fabric.STATUS[1:]})", [p[0] for p in fabric.PAGES]),
    ("Kognis Analyst (available now)", ["soc-analyst.html", "how-it-works.html", "analyst-features.html", "pricing.html", "analyst-faq.html", "download.html", "get-started.html"]),
    (f"Kognis SIEM (launches {siem.DATE})", ["siem.html", "siem-how-it-works.html", "siem-features.html", "siem-pricing.html", "siem-faq.html"]),
    (f"Kognis Tune ({tune.STATUS.lower()})", ["tune.html"] + [p[0] for p in tune.SUBPAGES]),
    ("Guides", [g[0] for g in guides.GUIDES] + [night.PAGE]),
    ("Company", (["demo.html"] if demo.ON else []) + ["security.html", "partners.html", "contact.html"]),
]


def llms_txt(pages):
    """A plain index for AI assistants that look for one. Google says it does
    not use this file, so nothing depends on it."""
    out = ["# Kognis", "", "> Kognis builds AI cyber security products: Kognis AI Fabric (plain-English threat detection that joins the others), Kognis Analyst (an AI SOC analyst), "
           "Kognis SIEM (an AI-native SIEM) and Kognis Tune (AI detection engineering and rule tuning).", ""]
    for title, files in LLMS_ORDER:
        out += [f"## {title}", ""]
        for f in files:
            h = pages.get(f) or (SRC / f).read_text()
            h = finish(h, f)
            t = re.search(r"<title>(.*?)</title>", h).group(1)
            d = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
            out.append(f"- [{t}]({DOMAIN}/{f}): {d}")
        out.append("")
    return "\n".join(out)


def main():
    index = (SRC / "soc-analyst.html").read_text()
    index = fix_shell(index, "soc-analyst.html")
    # --- Kognis Analyst page edits (idempotent) ---
    primary = (f'<a class="btn btn--primary btn--lg" href="download.html">\n            Download free\n            {DL_ICON}\n          </a>' if ON else
               f'<a class="btn btn--primary btn--lg" href="download.html">\n            Get the free edition\n            {ARROW}\n          </a>')
    hero_actions = f'<div class="hero__actions">\n          {primary}\n          <a class="btn btn--secondary btn--lg" href="pricing.html">See editions &amp; pricing</a>{demo.hero_button("soc-analyst.html")}\n        </div>'
    close_primary = (f'<a class="btn btn--primary btn--lg" href="download.html">\n              Download Kognis Community\n              {DL_ICON}\n            </a>' if ON else
                     f'<a class="btn btn--primary btn--lg" href="download.html">\n              Get Kognis Community\n              {ARROW}\n            </a>')
    close_actions = f'<div class="hero__actions" style="justify-content:center">\n            {close_primary}\n            <a class="btn btn--secondary btn--lg" href="pricing.html">Compare editions</a>\n          </div>'
    index = re.sub(r'<div class="hero__actions">.*?</div>', lambda m: hero_actions, index, count=1, flags=re.S)
    index = re.sub(r'<div class="hero__actions" style="justify-content:center">.*?</div>', lambda m: close_actions, index, count=1, flags=re.S)
    note = ("Free download. No sign-up, no credit card, no sales call." if ON
            else "Free Community edition coming soon. Paid editions from $750 a month, no sales call needed.")
    index = re.sub(r'<p class="cta-panel__note">.*?</p>', f'<p class="cta-panel__note">{note}</p>', index, count=1, flags=re.S)
    index = re.sub(r"    <!-- ==== (Editions teaser|Tools and links).*?(?=    <!-- ==== (Closing CTA|Product FAQ))", "", index, flags=re.S)
    index = re.sub(r'<h1([^>]*)><span class="eyebrow">.*?</span></span> ', r'<span class="eyebrow">Kognis Analyst, your AI SOC analyst</span>\n        <h1\1>', index, count=1)
    head_end = index.index("</head>")
    index = head_from(
        index[:head_end], "Kognis Analyst: Free AI SOC Analyst, 24/7 Alert Triage",
        f"Kognis Analyst is an AI SOC analyst that triages alerts 24/7 inside your SIEM and EDR. {SOC_DESC_TAIL}",
        "soc-analyst.html",
        "An AI SOC analyst that triages, investigates, and resolves security alerts 24/7 inside your existing SIEM and EDR, with your team in control.",
        '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + SOFTWARE + ',\n    '
        + crumbs("Kognis Analyst", "soc-analyst.html") + '\n  ]}') + index[head_end:]
    index = re.sub(r"    <!-- ==== Product FAQ ==== -->.*?<!-- ==== /Product FAQ ==== -->\n\n", "", index, flags=re.S)
    index = index.replace("    <!-- ==== Closing CTA", prod.A_TOOLS + "    <!-- ==== Closing CTA", 1)
    assert index.count('href="download.html"') >= 3, "Kognis Analyst CTA patch failed"
    (SRC / "soc-analyst.html").write_text(index)

    for f in ["how-it-works.html", "get-started.html", "contact.html"]:
        h = fix_shell((SRC / f).read_text(), f)
        if f == "get-started.html":
            h = re.sub(r'<div class="cta-panel">.*?</section>', lambda m: GS_CTA, h, count=1, flags=re.S)
        if f == "contact.html":
            h = re.sub(r'(<h2 class="contact-aside__title">Skip the sales call</h2>\s*<p class="contact-aside__text">).*?(</p>)',
                       lambda m: m.group(1) + CONTACT_TRY + m.group(2), h, count=1, flags=re.S)
        if f == "contact.html" and "Kognis Tune</option>" not in h:
            h = h.replace("              <option>Partner program</option>", "              <option>Kognis Tune</option>\n              <option>Partner program</option>", 1)
        if f == "contact.html" and "Kognis SIEM</option>" not in h:
            h = h.replace("              <option>Something else</option>",
                          "              <option>Kognis SIEM</option>\n              <option>Partner program</option>\n              <option>Something else</option>", 1)
        h = re.sub(r'\{"@type":"Organization","@id":"' + re.escape(DOMAIN) + r'/#org"[^\n]*?\},\n', ORG + ",\n", h)
        (SRC / f).write_text(h)

    tmpl = (SRC / "soc-analyst.html").read_text()
    pages = {
        "index.html": build_page(
            tmpl, "index.html",
            "Kognis: AI Cyber Security, AI SOC Analyst and SIEM",
            "AI cyber security products for organisations worldwide. Kognis Analyst is available now with a free edition. Kognis SIEM launches " + siem.DATE + ".",
            "AI that defends your business. Kognis Analyst is available now, and Kognis SIEM launches " + siem.DATE + ".",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    '
            + f'{{"@type":"WebSite","@id":"{DOMAIN}/#website","name":"Kognis","url":"{DOMAIN}/","publisher":{{"@id":"{DOMAIN}/#org"}}}}'
            + '\n  ]}', home.HOME_MAIN),
        "pricing.html": build_page(
            tmpl, "pricing.html",
            "Kognis Analyst Pricing: Free, Pro and Enterprise",
            "Kognis Analyst pricing: free Community edition, Pro at $750 a month, Enterprise at $1,650 a month, MSSP at $250 per client. No per-seat fees.",
            "Free Community edition. Pro $750/mo, Enterprise $1,650/mo, MSSP $250 per client/mo. No per-seat fees.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + SOFTWARE + ',\n    ' + FAQ_LD + ',\n    ' + crumbs("Pricing", "pricing.html") + '\n  ]}',
            PRICING_MAIN),
        "download.html": build_page(
            tmpl, "download.html",
            "Download Kognis Analyst: Free AI SOC Analyst" if ON else "Kognis Community — Free AI SOC Analyst (download coming soon)",
            "Download Kognis Community free. Install Docker Desktop, unzip, double-click Start Kognis, and triage your security alerts with AI on your own computer." if ON
            else "Kognis Community is a free AI SOC analyst for Mac, Windows and Linux. The download is coming soon; ask to be notified when it is ready.",
            "Free AI SOC analyst. Install in 3 steps on Mac, Windows or Linux. No sign-up, no credit card." if ON else "Free AI SOC analyst for Mac, Windows and Linux. Download coming soon.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + SOFTWARE + ',\n    '
            + (HOWTO if ON else '')
            + crumbs("Download", "download.html") + '\n  ]}',
            DOWNLOAD_MAIN),
        "siem.html": build_page(
            tmpl, "siem.html",
            "Kognis SIEM: AI-Native SIEM That Investigates Alerts",
            f"An AI-native SIEM that detects attacks as they happen and investigates alerts for you. The Standard edition launches {siem.DATE}.",
            f"The SIEM that investigates for you. Launches {siem.DATE}.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + siem.siem_ld() + ',\n    ' + crumbs("Kognis SIEM", "siem.html") + '\n  ]}',
            siem.SIEM_MAIN),
        night.PAGE: build_page(
            tmpl, night.PAGE,
            "3 am Test: Free Cyber Attack Readiness Check | Kognis",
            "Somebody breaks in on a Friday night. Answer five questions and see what time your organisation would find out. Free, about a minute, no sign-up.",
            "Somebody breaks in on a Friday night. What time would your organisation find out?",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("The 3 am Test", night.PAGE) + '\n  ]}',
            night.NIGHT_MAIN),
        "tune.html": build_page(
            tmpl, "tune.html", tune.TITLE, tune.DESC, "Fix the rule, not just the alert. " + tune.DESC,
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + tune.tune_ld() + ',\n    ' + crumbs("Kognis Tune", "tune.html") + '\n  ]}',
            tune.TUNE_MAIN),
        "partners.html": build_page(
            tmpl, "partners.html",
            "Security Partner Program for MSSPs and Resellers | Kognis",
            "Join the Kognis partner program for MSSPs, resellers and consultants. Refer, resell, manage or integrate Kognis Analyst, Kognis SIEM and Kognis Tune.",
            "Refer, resell, manage or integrate. Four products, one customer conversation.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Partners", "partners.html") + '\n  ]}',
            siem.PARTNERS_MAIN),
        "siem-how-it-works.html": build_page(
            tmpl, "siem-how-it-works.html", "How an AI-Native SIEM Works, Step by Step | Kognis SIEM",
            "Follow one alert through Kognis SIEM: Sigma rules check every event, AI agents investigate with cited evidence, and your team makes the decision.",
            "From a log line to a decision. See how Kognis SIEM detects and investigates.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("How it works", "siem-how-it-works.html") + '\n  ]}',
            siem.HOW_MAIN),
        "siem-features.html": build_page(
            tmpl, "siem-features.html", "Kognis SIEM Features: Detection, AI Investigation, Audit",
            "Every Kognis SIEM feature and when it arrives: log collection, Sigma detection, AI investigation, response, compliance reports and high availability.",
            "Enterprise SIEM capability, end to end, with the arrival date of each feature.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Features", "siem-features.html") + '\n  ]}',
            siem.FEATURES_MAIN),
        "siem-pricing.html": build_page(
            tmpl, "siem-pricing.html", "Kognis SIEM Pricing: Standard, Pro and MSSP Editions",
            f"Kognis SIEM pricing: Standard from ${siem.STANDARD_FROM} a month by log sources and rules, Pro with no upper limits and a connection to the AI Fabric.",
            f"Standard from ${siem.STANDARD_FROM} a month. Pro with no upper limits, ready to connect to the AI Fabric.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + siem.siem_ld() + ',\n    ' + crumbs("Pricing", "siem-pricing.html") + '\n  ]}',
            siem.SIEM_PRICING_MAIN),
        "siem-faq.html": build_page(
            tmpl, "siem-faq.html", "Kognis SIEM FAQ: Launch, Editions, Setup and AI",
            "Answers about Kognis SIEM: the launch date, the Standard, Pro and provider editions, the server you need, detection rules, AI models and where your data goes.",
            "The launch, the editions, setup, and where your data goes.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + siem.faq_ld(siem.FAQ) + ',\n    ' + crumbs("FAQ", "siem-faq.html") + '\n  ]}',
            siem.SIEM_FAQ_MAIN),
        "analyst-features.html": build_page(
            tmpl, "analyst-features.html", "Kognis Analyst Features and SIEM, EDR Integrations",
            "Kognis Analyst features by edition: AI alert triage, investigation, response, audit trail, and integrations with Splunk, Sentinel, CrowdStrike and more.",
            "Every feature, and the edition it starts in.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Features", "analyst-features.html") + '\n  ]}',
            prod.A_FEATURES_MAIN),
        "analyst-faq.html": build_page(
            tmpl, "analyst-faq.html", "AI SOC Analyst FAQ: Trust, Data, Setup, Cost | Kognis",
            "Answers about Kognis Analyst: which SIEM and EDR tools it connects to, how to trust its verdicts, where alert data goes and what it costs.",
            "What it does, how far you can trust it and what it needs.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + siem.faq_ld(prod.A_FAQ) + ',\n    ' + crumbs("FAQ", "analyst-faq.html") + '\n  ]}',
            prod.A_FAQ_MAIN),
        "security.html": build_page(
            tmpl, "security.html", "Security and Trust: Where Your Data Goes | Kognis",
            "How Kognis products handle security data: where logs are stored, which AI model reads them, what the AI may do, audit trails and how to report a problem.",
            "Where your data goes, what the AI may do and who stays in charge.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Security and trust", "security.html") + '\n  ]}',
            prod.SECURITY_MAIN),
        "privacy.html": build_page(
            tmpl, "privacy.html", "Privacy — Kognis",
            "How getkognis.com handles your data: no cookies, no tracking across sites, cookie-less visit counting, and what happens to emails you send us.",
            "No cookies, no ads, no selling data. How getkognis.com counts visits without identifying you.",
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Privacy", "privacy.html") + '\n  ]}',
            PRIVACY_MAIN),
        "404.html": build_page(
            tmpl, "404.html", "Page not found — Kognis", "This page does not exist.", "This page does not exist.",
            '{"@context":"https://schema.org","@graph":[' + ORG + ']}', NOTFOUND_MAIN, robots="noindex"),
    }
    for f, crumb, title, desc, line, body in tune.SUBPAGES:
        ld = {"tune-pricing.html": tune.tune_ld() + ",\n    ", "tune-faq.html": siem.faq_ld(tune.FAQ) + ",\n    "}.get(f, "")
        pages[f] = build_page(tmpl, f, title, desc, line,
                              '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + ld + crumbs(crumb, f) + '\n  ]}', body)
    for f, crumb, title, desc, line, body in fabric.PAGES:
        ld = {"ai-fabric.html": fabric.fabric_ld() + ",\n    ", "ai-fabric-faq.html": siem.faq_ld(fabric.FAQ) + ",\n    "}.get(f, "")
        pages[f] = build_page(tmpl, f, title, desc, line,
                              '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + ld + crumbs(crumb, f) + '\n  ]}', body)
    if demo.ON:
        pages["demo.html"] = build_page(
            tmpl, "demo.html", demo.TITLE, demo.DESC, demo.DESC,
            '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Live demo", "demo.html") + '\n  ]}', demo.DEMO_MAIN)
    pages["guides.html"] = build_page(
        tmpl, "guides.html", guides.HUB_TITLE, guides.HUB_DESC, guides.HUB_DESC,
        '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + crumbs("Guides", "guides.html") + '\n  ]}', guides.HUB_MAIN)
    for f, title, desc, head, _, body, cta in guides.GUIDES:
        trail = (f'{{"@type":"BreadcrumbList","itemListElement":['
                 f'{{"@type":"ListItem","position":1,"name":"Home","item":"{DOMAIN}/"}},'
                 f'{{"@type":"ListItem","position":2,"name":"Guides","item":"{DOMAIN}/guides.html"}},'
                 f'{{"@type":"ListItem","position":3,"name":"{head}","item":"{DOMAIN}/{f}"}}]}}')
        h = build_page(tmpl, f, title, desc, desc,
                       '{"@context":"https://schema.org","@graph":[\n    ' + ORG + ',\n    ' + guides.guide_ld(f, head, desc) + ',\n    ' + trail + '\n  ]}',
                       guides.guide_main(f, head, body, cta))
        pages[f] = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    brand = {"index.html", "guides.html", "security.html"} | {g[0] for g in guides.GUIDES}
    for f, h in pages.items():
        if f in brand:
            h = h.replace("assets/img/og-cover.png", "assets/img/og-brand.png")
            h = re.sub(r'(<meta property="og:image:alt" content=").*?(">)', r'\1Kognis. AI that defends your business.\2', h)
        if f == "index.html":
            h = h.replace(DOMAIN + "/index.html", DOMAIN + "/")
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/globe.js" defer></script>\n  <script src="assets/js/fabric.js" defer></script>\n  <script src="assets/js/night.js" defer></script>\n', 1)
        if f.startswith("ai-fabric"):
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/fabric.js" defer></script>\n  <script src="assets/js/launch.js" defer></script>\n', 1)
            h = h.replace("assets/img/og-cover.png", "assets/img/og-brand.png")
        if f.startswith("tune"):
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/launch.js" defer></script>\n', 1)
            h = h.replace("assets/img/og-cover.png", "assets/img/og-tune.png")
            h = re.sub(r'(<meta property="og:image:alt" content=").*?(">)', r'\1Kognis Tune. Fix the rule, not just the alert.\2', h)
        if f == "partners.html" or f.startswith("siem"):
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/launch.js" defer></script>\n', 1)
            h = h.replace("assets/img/og-cover.png", "assets/img/og-siem.png")
            h = re.sub(r'(<meta property="og:image:alt" content=").*?(">)', r'\1Kognis SIEM. The SIEM that investigates for you.\2', h)
        if f == night.PAGE:
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/launch.js" defer></script>\n  <script src="assets/js/night.js" defer></script>\n', 1)
            h = h.replace("assets/img/og-cover.png", "assets/img/og-3am.png")
            h = re.sub(r'(<meta property="og:image:alt" content=").*?(">)', r'\1An office block at 3:16 am with red windows. What time would you find out?\2', h)
        if f == "demo.html":
            h = h.replace('  <script src="assets/js/ui.js" defer></script>\n',
                          '  <script src="assets/js/ui.js" defer></script>\n  <script src="assets/js/demo.js" defer></script>\n', 1)
        if f == "404.html":
            # 404 is served from any path, so asset links must be root-relative.
            h = re.sub(r'(href|src)="(?!https?:|mailto:|/|#|data:)', r'\1="/', h)
            h = re.sub(r'\s*<link rel="canonical"[^>]*>', "", h)
        (SRC / f).write_text(h)

    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, prio, freq in [("", "1.0", "weekly"), ("siem.html", "1.0", "daily"), *((p[0], "0.9", "weekly") for p in fabric.PAGES), ("3am-test.html", "0.9", "weekly"), ("soc-analyst.html", "0.9", "weekly"), ("tune.html", "0.9", "weekly"), ("tune-how-it-works.html", "0.8", "weekly"), ("tune-features.html", "0.8", "weekly"), ("tune-pricing.html", "0.8", "weekly"), ("tune-faq.html", "0.7", "weekly"), ("download.html", "0.9", "weekly"), ("pricing.html", "0.9", "monthly"),
                             ("how-it-works.html", "0.8", "monthly"), ("analyst-features.html", "0.8", "monthly"), ("analyst-faq.html", "0.7", "monthly"),
                             ("siem-how-it-works.html", "0.8", "weekly"), ("siem-features.html", "0.9", "weekly"), ("siem-pricing.html", "0.8", "weekly"), ("siem-faq.html", "0.7", "weekly"), ("security.html", "0.7", "monthly"),
                             ("partners.html", "0.8", "monthly"), ("get-started.html", "0.6", "monthly"),
                             *([("demo.html", "0.9", "monthly")] if demo.ON else []), ("contact.html", "0.5", "yearly"), ("privacy.html", "0.3", "yearly"), ("guides.html", "0.6", "monthly")] + [(g[0], "0.7", "monthly") for g in guides.GUIDES]:
        sitemap.append(f"  <url>\n    <loc>{DOMAIN}/{path}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n"
                       f"    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>")
    sitemap.append("</urlset>\n")
    (SRC / "sitemap.xml").write_text("\n".join(sitemap))
    (SRC / "robots.txt").write_text(
        "# Kognis — allow all crawlers full access.\nUser-agent: *\nAllow: /\nDisallow: /tokens-preview.html\n\n"
        f"Sitemap: {DOMAIN}/sitemap.xml\n")
    (SRC / "assets/kognis-siem-launch.ics").write_text(siem.ICS, newline="")
    (SRC / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n")
    (SRC / ".well-known").mkdir(exist_ok=True)
    (SRC / ".well-known/security.txt").write_text(
        f"Contact: mailto:{EMAIL}\nExpires: 2027-12-01T00:00:00.000Z\nPreferred-Languages: en\n"
        f"Canonical: {DOMAIN}/.well-known/security.txt\nPolicy: {DOMAIN}/security.html#report\n")
    (SRC / "llms.txt").write_text(llms_txt(pages))
    (SRC / "CNAME").write_text("getkognis.com\n")
    (SRC / "version.json").write_text(json.dumps({"version": COMMUNITY_VERSION}) + "\n")
    for f in sorted(SRC.glob("*.html")):
        if f.name != "tokens-preview.html":
            f.write_text(finish(f.read_text(), f.name))


main()
