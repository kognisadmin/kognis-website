"""The Kognis brand home page: what Kognis solves, its products and where it
runs. Used by build_site.py. The Kognis Analyst has its own page,
soc-analyst.html."""
from guides import HOME_GUIDES
from product_pages import EDRS, QUEUE_PANEL, SIEMS
from night_page import HOME_BAND, PAGE as NIGHT
import fabric_page as fabric
import tune_page as tune
from siem_pages import ARROW, CASE_PANEL, DATE, IC, SHORT, svg

IC = dict(IC, **{
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "file": '<path d="M6 3h8l4 4v14H6z"/><path d="M9 12h6M9 16h6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
})

TAGLINE = "AI security products for organisations anywhere in the world."

SOC, SIEM = ("soc-analyst.html", "Kognis Analyst"), ("siem.html", "Kognis SIEM")  # SIEM is listed with its launch date
TUNE = ("tune.html", "Kognis Tune")
PROBLEMS = [
    ("bell", "Too many alerts, too few people", "AI triages every alert and explains its verdict, so your team starts with the ones that matter. Kognis Tune will then fix noisy rules at the source.", [SOC, TUNE]),
    ("moon", "Nobody watching at 3 am", "Attackers pick nights and holidays. Triage and investigation run around the clock.", [SOC]),
    ("stack", "Logs scattered across tools", "Bring computers, servers, firewalls and apps into one place, and ask questions in plain language.", [SIEM]),
    ("term", "Security tools that take months to set up", "Kognis products install on your own machine or server, with starter rules and guided steps.", [SOC, SIEM]),
    ("search", "AI you cannot check", "Every verdict comes with its reasoning and evidence, so your team can agree or overrule it.", [SOC, SIEM]),
    ("file", "Auditors asking for proof", "Actions by people and by AI are recorded, so you can show what happened and who decided.", [SOC, SIEM]),
]

GLOBAL = [
    ("globe", "Runs in your country", "Install Kognis on your own servers, wherever they are. Your logs and cases are stored there, under your control."),
    ("moon", "Covers every time zone", "AI works the same at noon in Mumbai and midnight in New York, with no shifts to fill."),
    ("users", "Grows through local partners", 'We are building a network of partners who know their own markets. <a href="partners.html">Join the partner program</a>.'),
]

problems_html = "\n".join(f"""          <li class="value__item problem" data-reveal>
            {svg(IC[i], "value__icon")}
            <h3 class="value__label">{t}</h3>
            <p class="value__text">{d}</p>
            <p class="problem__by">Solved by {" and ".join(f'<a href="{h}">{n}</a>' for h, n in by)}{f", from {SHORT}" if by == [SIEM] else ""}</p>
          </li>""" for i, t, d, by in PROBLEMS)


def _global():
    return "\n".join(f"""          <li data-reveal>
            {svg(IC[i], "value__icon")}
            <h3 class="value__label">{t}</h3>
            <p class="value__text">{d}</p>
          </li>""" for i, t, d in GLOBAL)


# name, page, status, tone, headline, text, points, figure, (button, link), pricing link or None
ROWS = [
    ("Kognis Analyst", "soc-analyst.html", "Available now", "now", "Every alert investigated, day and night",
     "Kognis Analyst works inside the SIEM and EDR you already run. It triages each alert, explains its verdict and leaves the decision with your team.",
     ["Connects to 5 SIEM and 6 endpoint platforms", "Starts in shadow mode, so you can test it first", "Free Community edition, with Pro from $750 a month"],
     QUEUE_PANEL, ("Download free", "download.html"), "pricing.html"),
    ("Kognis SIEM", "siem.html", f"Launches {DATE}", "pro", "A SIEM that opens the case for you",
     "Kognis SIEM collects your logs, detects attacks as they happen and puts AI agents on the case. Each finding points to the event behind it.",
     ["Installs with one command on your own server", "Open formats: Sigma rules and OCSF events", "Standard, Pro and service provider editions"],
     CASE_PANEL, ("Join the launch list", "siem.html#launch"), "siem-pricing.html"),
    ("Kognis Tune", "tune.html", tune.STATUS, "later", "Better rules from every false alarm",
     "Kognis Tune learns from triage results and rewrites the rules that waste your time. It works with Kognis SIEM, and Tune Pro adds five more SIEMs.",
     ["Tests each change before you decide", f"Free Community edition, with Pro at ${tune.PRO_PRICE} a month", "Nothing goes live until you approve it"],
     tune.PANEL, tune.BUTTON, "tune-pricing.html"),
]


def _row(name, page, status, tone, head, text, points, figure, btn, pricing):
    price = f'<a href="{pricing}">See {name} pricing</a>' if pricing else ""
    return f"""        <article class="showcase">
          <div class="showcase__text">
            <p class="showcase__name"><a href="{page}">{name}</a> <span class="when when--{tone}">{status}</span></p>
            <h3>{head}</h3>
            <p>{text}</p>
            <ul class="ticks">{"".join(f"<li>{p}</li>" for p in points)}</ul>
            <div class="hero__actions"><a class="btn btn--primary" href="{btn[1]}">{btn[0]}</a><a class="btn btn--secondary" href="{page}">Explore {name}</a></div>
            <p class="showcase__more">{price}</p>
          </div>
          <div class="showcase__figure">
            {figure.replace(" data-hero-anim", "")}
          </div>
        </article>"""


products_html = "\n".join(_row(*r) for r in ROWS)

TOOLS = f"""    <section class="toolstrip" aria-labelledby="strip-title">
      <div class="container">
        <h2 class="toolstrip__title" id="strip-title">Kognis Analyst connects to the security tools you already own</h2>
        <ul>{"".join(f"<li>{x}</li>" for x in SIEMS + EDRS)}</ul>
      </div>
    </section>
"""

TRUST = [
    ("Runs on your own servers", "Your logs and cases stay where you install them."),
    ("AI with fixed limits", "Rules outside the model decide what it may do."),
    ("Evidence for every verdict", "Check the reasoning before you act on it."),
    ("A full audit trail", "Actions by people and by AI are recorded."),
]

SECURITY_BAND = f"""    <section class="section section--dark" aria-labelledby="trust-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="trust-title">Built for the security review</h2>
          <p class="lede">A security product sees your most sensitive records. You should know exactly what happens to them.</p>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in TRUST)}
        </dl>
        <p class="section__more"><a class="btn btn--secondary btn--lg" href="security.html">Read about security and trust {ARROW}</a></p>
      </div>
    </section>
"""

HOME_MAIN = f"""  <main id="main">
    <section class="hero hero--brand container" aria-labelledby="hero-title">
      <div class="hero__content">
        <span class="eyebrow">AI cyber security</span>
        <h1 class="hero__title" id="hero-title">AI that defends your business.</h1>
        <p class="lede hero__lede">Kognis builds AI security products for organisations anywhere in the world. They watch your systems, investigate threats and show the evidence. Your team makes the decisions.</p>
        <div class="hero__actions">
          <a class="btn btn--primary btn--lg" href="{NIGHT}">Take the 3 am test {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="#ai-fabric">See our flagship</a>
        </div>
      </div>
      <div class="hero__visual">
        <!-- Drawn by globe.js. Without JS the Kognis mark still shows. -->
        <div class="globe" data-globe role="img" aria-label="A turning globe. Threats appear in different places, Kognis investigates each one, and it is marked ready for a decision.">
          <canvas aria-hidden="true"></canvas>
          <svg class="globe__mark" viewBox="8 8 48 48" aria-hidden="true"><rect x="8" y="8" width="48" height="48" rx="12" fill="#d7261e"/><g fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"><path d="M26 20V44M26 32L42 20M26 32L42 44"/></g></svg>
        </div>
      </div>
    </section>

{fabric.band("h2", "ai-fabric", ("Meet Kognis AI Fabric", "ai-fabric.html"), ("Ask for a demo", "ai-fabric.html#ask"))}

{TOOLS}
    <section class="section" id="products" aria-labelledby="products-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="products-title">The products it brings together</h2>
          <p class="lede">Start with the one you need. Kognis AI Fabric joins them when you are ready.</p>
        </div>
{products_html}
        <h3 class="loop__title">How they work together</h3>
{tune.loop(level="h4")}
      </div>
    </section>

{HOME_BAND}
    <section class="section" aria-labelledby="problems-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="problems-title">The security problems we solve</h2>
          <p class="lede">Most organisations fight the same battles, whatever their size or country. These are the ones Kognis takes on.</p>
        </div>
        <ul class="value__grid value__grid--three">
{problems_html}
        </ul>
      </div>
    </section>

{SECURITY_BAND}
    <section class="section" aria-labelledby="global-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="global-title">Made for security teams everywhere</h2>
          <p class="lede">Attacks ignore borders. Kognis is built to work the same way for a small firm in one city and a large one in many countries.</p>
        </div>
        <ul class="reach">
{_global()}
        </ul>
      </div>
    </section>

{HOME_GUIDES}
    <section class="section" aria-labelledby="home-cta-title">
      <div class="container">
        <div class="cta-panel">
          <h2 class="cta-panel__title" id="home-cta-title">Which problem would you solve first?</h2>
          <p class="cta-panel__text">Try Kognis Analyst free today, or be first in line for Kognis SIEM on {DATE}.</p>
          <div class="hero__actions" style="justify-content:center">
            <a class="btn btn--primary btn--lg" href="download.html">Download Kognis Analyst free</a>
            <a class="btn btn--secondary btn--lg" href="siem.html#launch">Join the SIEM launch list</a>
          </div>
        </div>
      </div>
    </section>
  </main>"""
