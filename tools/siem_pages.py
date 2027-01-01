"""Kognis SIEM launch content: siem.html, partners.html and the pricing
and header pieces that point at them. Used by build_site.py.

What the copy promises must match the KognisSIEM feature list. Three labels
say when each capability arrives:
  now   = in SIEM Standard on launch day
  pro   = in SIEM Pro, which follows the launch
  later = on the roadmap after that"""
import datetime
import html
import json
import re

import demo_page as demo

# ---- The one date -----------------------------------------------------------
# Change it here, run build_site.py, and every page, the countdown, the
# calendar file and the search data follow.
SIEM_LAUNCH = datetime.date(2027, 1, 11)
# -----------------------------------------------------------------------------

DATE = f"{SIEM_LAUNCH:%B} {SIEM_LAUNCH.day}, {SIEM_LAUNCH.year}"
SHORT = f"{SIEM_LAUNCH:%b} {SIEM_LAUNCH.day}, {SIEM_LAUNCH.year}"
ISO = SIEM_LAUNCH.isoformat()
EMAIL = "admin@getkognis.com"
DOMAIN = "https://getkognis.com"


def svg(paths, cls="", extra=' aria-hidden="true"'):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}>{paths}</svg>')


ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', "btn__arrow")
CAL = svg('<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>')
IC = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "link": '<path d="M9 15l6-6"/><path d="M11 6l2-2a4 4 0 0 1 6 6l-2 2M13 18l-2 2a4 4 0 0 1-6-6l2-2"/>',
    "term": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M13 15h4"/>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><path d="M16 5.5a3 3 0 0 1 0 5M18 20a6 6 0 0 0-3-5"/>',
    "tag": '<path d="M4 4h8l8 8-8 8-8-8z"/><circle cx="8.5" cy="8.5" r="1"/>',
    "stack": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>',
}


# ------------------------------------------------------------ site-wide ----
ANNOUNCE = f"""<!-- ==== ANNOUNCEMENT ==== -->
  <div class="announce" role="region" aria-label="Announcement">
    <a class="announce__link container" href="siem.html"><strong>Kognis SIEM launches {DATE}.</strong> <span>The SIEM that investigates for you.</span> <span class="announce__more">See what's coming</span></a>
  </div>
  <!-- ==== /ANNOUNCEMENT ==== -->"""


def countdown():
    """Static date without JS; launch.js fills in the numbers and hides the
    clock again once the date has passed. It never claims the product is out."""
    cells = "".join(f'<div class="countdown__cell"><span class="countdown__num" data-unit="{u}">--</span>'
                    f'<span class="countdown__unit">{u}</span></div>' for u in ("days", "hours", "minutes", "seconds"))
    return (f'<div class="countdown" data-countdown="{ISO}">\n'
            f'          <p class="countdown__date">Launching <time datetime="{ISO}">{DATE}</time></p>\n'
            f'          <div class="countdown__clock" role="timer" aria-label="Time until launch" hidden>{cells}</div>\n'
            f'        </div>')


ICS = "\r\n".join([
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Kognis//Launch//EN", "BEGIN:VEVENT",
    f"UID:kognis-siem-launch-{SIEM_LAUNCH.year}@getkognis.com", "DTSTAMP:20261224T000000Z",
    f"DTSTART;VALUE=DATE:{SIEM_LAUNCH:%Y%m%d}",
    f"DTEND;VALUE=DATE:{SIEM_LAUNCH + datetime.timedelta(days=1):%Y%m%d}",
    "SUMMARY:Kognis SIEM launches", f"DESCRIPTION:The AI-native SIEM from Kognis. {DOMAIN}/siem.html",
    f"URL:{DOMAIN}/siem.html", "END:VEVENT", "END:VCALENDAR", ""])


# ------------------------------------------------- shared pieces ----
def explore(name, items):
    """The closing link row on a product overview: the rest of its menu."""
    lis = "\n".join(f'          <li><a href="{h}"><strong>{t}</strong> <span>{d}</span></a></li>' for h, t, d in items)
    return f"""    <section class="section section--tight" aria-labelledby="explore-title">
      <div class="container">
        <h2 class="explore__title" id="explore-title">Look closer at {name}</h2>
        <ul class="explore">
{lis}
        </ul>
      </div>
    </section>"""


def page_head(eyebrow, title, lede, extra=""):
    return f"""      <div class="page__head">
        <span class="eyebrow">{eyebrow}</span>
        <h1 id="page-title">{title}</h1>
        <p class="lede">{lede}</p>{extra}
      </div>"""


def cta(title, text, primary, secondary, note=""):
    n = f'\n          <p class="cta-panel__note">{note}</p>' if note else ""
    return f"""    <section class="section section--tight" aria-labelledby="cta-title">
      <div class="container">
        <div class="cta-panel">
          <h2 class="cta-panel__title" id="cta-title">{title}</h2>
          <p class="cta-panel__text">{text}</p>
          <div class="hero__actions">
            <a class="btn btn--primary btn--lg" href="{primary[1]}">{primary[0]} {ARROW}</a>
            <a class="btn btn--secondary btn--lg" href="{secondary[1]}">{secondary[0]}</a>
          </div>{n}
        </div>
      </div>
    </section>"""


def faq_groups(groups):
    """Questions under topic headings, all open to search engines."""
    return "\n".join(f"""        <section class="faqs" aria-labelledby="faq-{i}">
          <h2 class="faqs__topic" id="faq-{i}">{topic}</h2>
          <div class="faq">
{chr(10).join(f"            <details{' open' if not (i or j) else ''}><summary>{q}</summary><p>{a}</p></details>" for j, (q, a) in enumerate(items))}
          </div>
        </section>""" for i, (topic, items) in enumerate(groups))


# ------------------------------------------------------------ siem.html ----
CASE_PANEL = """<figure class="casefile" data-hero-anim>
          <div class="casefile__bar"><span>Case 142</span><span class="casefile__sev">High</span></div>
          <p class="casefile__title">Possible account takeover on FIN-LT-07</p>
          <ol class="casefile__steps">
            <li><time>09:41:07</time><p>Rule fires: 38 failed sign-ins, then one success. <code>ev-7f3a</code></p></li>
            <li><time>09:41:10</time><p>AI opens the case and plans what to check.</p></li>
            <li><time>09:41:31</time><p>First sign-in from this address in 7 days. <code>ev-81c0</code></p></li>
            <li><time>09:41:48</time><p>PowerShell started 40 seconds after sign-in. <code>ev-83d2</code></p></li>
          </ol>
          <div class="casefile__verdict">
            <p class="casefile__call">Verdict: attack</p>
            <p>Disable the account and isolate the laptop. <strong>Waiting for your decision.</strong></p>
          </div>
          <figcaption>Illustrative example of an AI investigation. Every claim points to the event behind it.</figcaption>
        </figure>"""

TARGETS = [
    ("1 command", "to install the whole SIEM on a Linux server"),
    ("10 minutes", "or less from that command to a running SIEM"),
    ("5 seconds", "from a log arriving to an alert"),
    ("2 minutes", "from an alert to the first AI finding"),
]

WHY = [
    ("search", "It investigates before you look",
     "An alert opens an investigation, not a ticket. AI agents plan the work, gather evidence and reach a verdict: attack, harmless or unsure."),
    ("chat", "Ask in your own words",
     "Type a question and get the answer with the search behind it. Edit that search, run it again, or write your own. No query language to learn first."),
    ("link", "Every claim shows its evidence",
     "Each finding cites the exact events that support it. A claim with no event behind it is removed before you see it."),
    ("shield", "Guardrails the AI cannot argue with",
     "Fixed rules outside the model decide what it may do. Agents only read, log text is never treated as an instruction, and each step is audited."),
]

VERSUS = [
    ("When an alert fires", "It joins a queue and waits for an analyst", "It is grouped into a case and AI starts investigating"),
    ("Searching", "Learn the vendor's query language", "Ask in plain language, then edit the search"),
    ("Where AI fits", "An assistant added on top of an older product", "Part of the core, using the same tools and data as your analysts"),
    ("Event data", "The vendor's own format", "OCSF, the open security schema"),
    ("Detection rules", "Written for one product", "Sigma, the open rule format, with your own rules welcome"),
    ("Getting started", "A project with a consultant", "One command on one server"),
    ("If the AI model is down", "Varies", "Rules, alerts and search keep working"),
]

CAPS = [
    ("Collect", "plug", [
        ("now", "Windows and Linux collectors"), ("now", "Firewall and switch logs over syslog, CEF and LEEF"),
        ("now", "Any app over HTTP or OpenTelemetry"), ("now", "Unknown logs kept and searchable"),
        ("pro", "AWS, Azure, Google Cloud and Kubernetes"), ("pro", "Microsoft 365, Okta and endpoint tools"),
        ("pro", "Filtering and routing to control cost")]),
    ("Detect", "eye", [
        ("now", "Sigma rules on every event, in real time"), ("now", "Correlation across counts and sequences"),
        ("now", "30 starter rules mapped to MITRE ATT&amp;CK"), ("now", "Your own rules and exceptions"),
        ("pro", "Connection to the AI Fabric, licensed separately"),
        ("pro", "Threat intelligence over STIX and TAXII"),
        ("later", "Unusual behaviour detection and risk scoring")]),
    ("Investigate", "search", [
        ("now", "AI investigation of severe cases, with cited evidence"), ("now", "Plain-language questions"),
        ("now", "Alerts grouped into cases with a timeline"),
        ("pro", "AI investigation of every case, checked by a second AI"), ("pro", "MCP access for your own AI tools"),
        ("later", "Scheduled AI threat hunting"), ("later", "Search across other data stores")]),
    ("Respond", "term", [
        ("now", "Recommended next steps from AI"), ("now", "Assign, comment on and close cases"), ("now", "Email notifications"),
        ("pro", "Jira and ServiceNow ticketing"), ("pro", "Webhooks and chat tools"),
        ("later", "Automated response playbooks"), ("later", "AI containment, approved in advance")]),
    ("Govern", "shield", [
        ("now", "Second factor and role-based access"), ("now", "Audit log of people and AI"),
        ("now", "Encrypted internal connections"), ("now", "Masking before data reaches a model"),
        ("pro", "Single sign-on and custom roles"), ("pro", "PCI DSS, ISO 27001, HIPAA and SOC 2 reports"),
        ("pro", "Legal hold and tamper evidence")]),
    ("Scale", "stack", [
        ("now", "Full SIEM on one server"), ("now", "Backup, restore and upgrade"), ("now", "Open API"),
        ("pro", "High availability across servers"), ("pro", "Low-cost long-term storage in open Iceberg tables"),
        ("pro", "AI model in your own cloud, or a local one"), ("later", "Many customers on one platform")]),
]
WHEN = {"now": "Launch day", "pro": "Pro", "later": "Roadmap"}

STEPS = [
    ("term", "Install", "Run one command on a Linux server with 4 CPU cores and 8 GB of memory. It checks the server first and changes nothing if something is missing."),
    ("plug", "Connect", "Add the collector to Windows and Linux machines, and point firewalls, switches and apps at the server."),
    ("eye", "Detect", "The starter rules are already on. They watch every log from every connected source and raise alerts within seconds."),
    ("chat", "Ask", "Add your own AI model account. Investigations start on their own, and you can ask your first question."),
]


def plan(tag, name, price, per, sub, items, label, href, primary, note):
    lis = "\n".join(f"            <li>{i}</li>" for i in items)
    return f"""        <li class="plan{' plan--featured' if primary else ''}" data-reveal>
          <span class="plan__tag">{tag}</span>
          <h3 class="plan__name">{name}</h3>
          <p class="plan__price">{price}<span class="plan__per">{per}</span></p>
          <p class="plan__sub">{sub}</p>
          <ul class="plan__list">
{lis}
          </ul>
          <a class="btn btn--{'primary' if primary else 'secondary'}" href="{href}">{label}</a>
          <p class="plan__note">{note}</p>
        </li>"""


# ---- Editions ---------------------------------------------------------------
# Three editions, chosen by GCS 2026-12-31: Standard, Pro and providers (MSSP).
# There is no Community edition of Kognis SIEM. Standard launches on SIEM_LAUNCH
# and is priced by log sources and active rules, from the price below. Pro has
# no upper limit on either, runs as many instances, and can connect to the AI
# Fabric, as can the provider edition. Standard cannot. The AI Fabric licence is
# separate and never included, so do not write that an edition includes it. GCS gave no public price for Pro or providers.
STANDARD_FROM = 49  # US dollars a month, the lowest price
# -----------------------------------------------------------------------------

PLANS = [
    plan(f"Launches {SHORT}", "SIEM Standard", f"From ${STANDARD_FROM}", "a month, by log sources and active rules", "For organisations that want real-time detection and AI investigation on their own server.",
         ["Priced by the number of log sources", "Priced by the number of rules you activate", "Sigma rules on every event, in real time", "AI investigation of severe cases, with cited evidence", "Questions in plain language", "30 starter rules, plus your own",
          "Email support, next business day", "Your own server, your own AI model account"],
         "Join the launch list", "siem.html#launch", False, "Prices in US dollars"),
    plan("Connects to AI Fabric", "SIEM Pro", "By quote", "By log sources, rules and servers", "For organisations that need every source, longer history and proof for auditors.",
         ["<strong>Ready to connect to the AI Fabric (licensed separately)</strong>", "Everything in Standard", "No upper limit on log sources or rules", "Cloud, Microsoft 365 and endpoint sources", "AI investigation of every case, checked by a second AI", "Agreed support response time and a named contact",
          "Many instances across your servers, sized for the load", "Single sign-on and compliance reports", "Runs beside your current SIEM and imports its rules"],
         "Apply as a founding customer", "siem.html#launch", True, "Founding customers help decide what we build next"),
]
# -----------------------------------------------------------------------------

# The provider edition has its own section, not a column beside Standard and Pro
# (GCS, 2026-12-31). None of this is confirmed as built, so it stays "planned".
PROVIDERS = [
    ("All clients in one console", "Work across every client from one place, with each client's data kept apart."),
    ("One licence, shared", "Move log sources between clients under a single licence."),
    ("Access by client", "Give each analyst access only to the clients they look after."),
    ("Reports in your brand", "Dashboards and reports for each client, with your name on them."),
    ("One rule, many clients", "Write a rule once and send it to many clients at the same time."),
    ("Free licence for your own company", "Protect your own business with the product you sell."),
    ("Partner onboarding", "Help from our team to set up your first clients."),
]

# Accepted by GCS 2026-12-31. History lengths are not confirmed by the product
# team yet, so they are marked as planned.
COMPARE = [
    ("Availability", DATE, "After Standard; founding customers first"),
    ("Price", f"From ${STANDARD_FROM} a month", "By quote"),
    ("Connection to the AI Fabric", "&mdash;", "Available; AI Fabric licence sold separately"),
    ("Number of log sources", "Sets the price", "No upper limit"),
    ("Number of active rules", "Sets the price", "No upper limit"),
    ("Computers, servers, network devices and apps", "Included", "Included"),
    ("Cloud, Microsoft 365, Okta and endpoint tools", "&mdash;", "Included"),
    ("Real-time detection with Sigma rules", "Included", "Included"),
    ("AI investigation", "Severe cases", "Every case, checked by a second AI"),
    ("Plain-language questions", "Included", "Included"),
    ("Searchable log history", "90 days (planned)", "1 year (planned)"),
    ("Threat intelligence feeds", "&mdash;", "Included"),
    ("Automated response, approved by a person", "&mdash;", "Planned"),
    ("Unusual behaviour detection", "&mdash;", "Planned"),
    ("Servers", "One", "Many instances on servers sized for your log sources"),
    ("Single sign-on and compliance reports", "&mdash;", "Included"),
    ("AI model", "Hosted model, your own account", "Hosted, in your own cloud, or local"),
    ("Support", "Email, next business day", "Agreed response time and a named contact"),
    ("Encryption, audit log, AI guardrails, security fixes", "Included", "Included"),
]

FABRIC = "The AI Fabric joins Kognis SIEM, Kognis Analyst and Kognis Tune in one closed loop. Say what you want to change in plain English. Tune turns it into a rule, a person approves it, Kognis SIEM runs it, and Kognis Analyst watches the result. SIEM Pro and SIEM for providers can connect to it. The AI Fabric licence is separate and is not included in either edition."

FABRIC_STEPS = [
    ("chat", "Ask", "Describe the change you want in plain English."),
    ("code", "Tune", "Kognis Tune turns it into a detection rule, and a person approves it."),
    ("eye", "Detect", "Kognis SIEM runs the new rule on your events."),
    ("search", "Watch", "Kognis Analyst watches the alerts it raises, and the loop starts again."),
]

FAQ = [
    ("The launch", [
        ("When can I get Kognis SIEM?",
         f"Kognis SIEM is in development and launches on {DATE} with the Standard edition. SIEM Pro follows, and founding customers get it first. Join the launch list and we will email you when each one is ready."),
        ("What makes it AI native?",
         "AI is part of the core, not an add-on. Alerts are grouped into cases and AI agents investigate them on their own, using the same search tools your analysts use. You can also ask questions in plain language. Rules still check every event, so detection never depends on a model."),
        ("I already have a SIEM. Is this for me?",
         'If you are happy with it, <a href="soc-analyst.html">Kognis Analyst</a> works inside the SIEM and EDR you run today. If you want to replace it, SIEM Pro is planned to run beside your current SIEM and import its rules, so you can move gradually.'),
        ("Is it for managed security providers?",
         'SIEM for providers (MSSP), with many customers on one platform, is on the roadmap after Pro. Today, the MSSP edition of <a href="pricing.html">Kognis Analyst</a> already serves many clients.'),
    ]),
    ("Editions and price", [
        ("Which editions are there?",
         "Three. SIEM Standard covers detection on every event and AI investigation of severe cases, on one server. SIEM Pro adds AI investigation of every case, the option to connect to the AI Fabric, unlimited log sources and rules, cloud and endpoint sources, high availability, single sign-on and compliance reports. SIEM for providers is for MSSPs and MDR teams that serve many customers."),
        ("Does SIEM Standard connect to Kognis Analyst and Kognis Tune?",
         "No. That connection is the AI Fabric. SIEM Pro and SIEM for providers can connect to it, with a separate AI Fabric licence."),
        ("What is the AI Fabric?", FABRIC),
        ("Does the AI investigate every case?",
         "In SIEM Pro, yes, within the AI budget you set, and a second AI checks the result. In SIEM Standard, it investigates severe cases. In both editions, rules check every event and every alert reaches your team."),
        ("Is there a free edition?",
         'No. Kognis SIEM is licensed. If you want to try Kognis at no cost, <a href="download.html">Kognis Analyst</a> has a free Community edition that works with the SIEM and EDR you already run. It does not connect to Kognis SIEM or other Kognis products.'),
        ("What does it cost?",
         f'SIEM Standard starts at ${STANDARD_FROM} a month. The price depends on how many log sources you connect and how many rules you activate. SIEM Pro and SIEM for providers are priced by quote. <a href="contact.html">Tell us</a> what you need to cover and we will reply with a price. You connect your own AI model account and pay that provider directly.'),
    ]),
    ("Setup", [
        ("What server do I need?", "One Linux server with 4 CPU cores and 8 GB of memory to get started. One command installs it. It checks the server first and changes nothing if something is missing."),
        ("Which logs can it collect at launch?", "Windows and Linux machines through a collector, firewalls and switches over syslog, CEF and LEEF, and any app over HTTP or OpenTelemetry. Cloud, Microsoft 365, Okta and endpoint sources come with Pro."),
        ("Which detection rules does it use?", "Sigma, the open rule format. It comes with 30 starter rules mapped to MITRE ATT&amp;CK, and you can add your own."),
        ("What format are events stored in?", "OCSF, the open security schema, so your data is not tied to one vendor's format. Logs it does not recognise are kept and stay searchable."),
    ]),
    ("AI and your data", [
        ("Does my data leave my network?",
         "Your logs are stored on your own server. For investigations and questions, log excerpts go to the AI model account you connect, and secrets and personal data can be masked first. Pro adds a model in your own cloud or a local one, for sites where nothing may leave."),
        ("What can the AI change?", "Nothing on your systems at launch. The agents only read and recommend, and each step they take is in the audit log. Containment that you approve in advance is on the roadmap."),
        ("What if the AI model is unavailable?", "Rules, alerts and search keep working. Cases wait, clearly marked as not yet investigated, until the model is back."),
    ]),
]


def features_html(caps, when):
    out = []
    for name, icon, items in caps:
        lis = "\n".join(f'              <li><span>{t}</span><span class="when when--{w}">{when[w]}</span></li>' for w, t in items)
        out.append(f"""          <li class="card caps__group" data-reveal>
            <h3 class="caps__name"><span class="icon-tile" aria-hidden="true">{svg(IC[icon])}</span>{name}</h3>
            <ul class="caps__list">
{lis}
            </ul>
          </li>""")
    return "\n".join(out)


def table(caption, head, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    tr = "\n".join(f'              <tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f"""        <div class="table-wrap">
          <table class="compare compare--fit">
            <caption>{caption}</caption>
            <thead><tr>{th}</tr></thead>
            <tbody>
{tr}
            </tbody>
          </table>
        </div>"""


def pipeline(steps):
    return "\n".join(f"""          <li class="pipeline__step" data-reveal>
            {svg(IC[i], "pipeline__icon")}
            <p class="pipeline__label">{t}</p>
            <p class="pipeline__sub">{d}</p>
          </li>""" for i, t, d in steps)


def values(items, icons=IC):
    return "\n".join(f"""          <li class="value__item" data-reveal>
            {svg(icons[i], "value__icon")}
            <h3 class="value__label">{t}</h3>
            <p class="value__text">{d}</p>
          </li>""" for i, t, d in items)


def field(fid, label, typ="text", auto="", required=True, error="", hint=""):
    req = " required" if required else ""
    ac = f' autocomplete="{auto}"' if auto else ""
    opt = "" if required else ' <span class="field__opt">(optional)</span>'
    h = f'\n            <span class="field__hint" id="{fid}-hint">{hint}</span>' if hint else ""
    desc = (f"{fid}-hint " if hint else "") + f"{fid}-error"
    tail = f' data-error="{error}" aria-describedby="{desc}"'
    if typ == "textarea":
        ctrl = f'<textarea id="{fid}" name="{label}" rows="4"{req}{tail}></textarea>'
    else:
        ctrl = f'<input type="{typ}" id="{fid}" name="{label}"{ac}{req}{tail}>'
    return f"""          <div class="field">
            <label for="{fid}">{label}{opt}</label>{h}
            {ctrl}
            <span class="field__error" id="{fid}-error" aria-live="polite"></span>
          </div>"""


def select(fid, label, options):
    o = "".join(f"<option>{x}</option>" for x in options)
    return f"""          <div class="field">
            <label for="{fid}">{label}</label>
            <select id="{fid}" name="{label}">{o}</select>
          </div>"""


def mailform(fid, subject, fields, button):
    """Same contract as the contact form: nothing leaves the page until the
    visitor presses Send in their own email app."""
    body = "\n".join(fields)
    return f"""        <form class="form" id="{fid}" data-mailform="{subject}" action="mailto:{EMAIL}" method="post" enctype="text/plain" novalidate>
          <p class="form__status" role="status" aria-live="polite"></p>
{body}
          <button type="submit" class="btn btn--primary btn--lg">{button}</button>
          <p class="form__footnote">Opens your email app with the message ready to send to <a href="mailto:{EMAIL}">{EMAIL}</a>. We use it only to reply to you.</p>
        </form>"""


NAME = lambda p: field(p + "-name", "Name", auto="name", error="Please enter your name.")
MAIL = lambda p: field(p + "-email", "Work email", "email", "email", error="Please enter a valid email address.")
ORGN = lambda p: field(p + "-org", "Organisation", auto="organization", error="Please enter your organisation.")

SIEM_FORM = mailform("launch-form", "Kognis SIEM launch list", [
    NAME("ll"), MAIL("ll"), ORGN("ll"),
    select("ll-edition", "I am interested in", ["SIEM Standard", "SIEM Pro, as a founding customer", "SIEM for providers (MSSP)", "Not sure yet"]),
    field("ll-current", "What do you use today?", required=False, hint="Your current SIEM, or none. It helps us prepare."),
], "Join the launch list")


def faq_html(faq):
    return "\n".join(f"""          <details>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>""" for q, a in faq)


ASK_PANEL = """<figure class="casefile ask" data-hero-anim>
          <div class="casefile__bar"><span>Ask Kognis SIEM</span><span>3 results</span></div>
          <p class="casefile__title">Who signed in from a new country this week?</p>
          <ul class="ask__search" aria-label="The search behind the answer"><li>Event: sign-in</li><li>Result: success</li><li>Country: first seen</li><li>Last 7 days</li></ul>
          <ol class="casefile__steps">
            <li><span>a.novak</span><p>Brazil, Tuesday 08:14. Known laptop, travel likely. <code>ev-20b1</code></p></li>
            <li><span>r.mehta</span><p>Singapore, Wednesday 11:02. Known phone. <code>ev-2c77</code></p></li>
            <li><span>svc-print</span><p>Romania, Thursday 02:51. Service account, never used abroad. <code>ev-31f4</code></p></li>
          </ol>
          <div class="casefile__verdict"><p><strong>Look at svc-print first.</strong> Change any part of the search and run it again.</p></div>
          <figcaption>Illustrative example of a plain-language question.</figcaption>
        </figure>"""

FLOW = [
    ("Collect", "Logs arrive from computers, servers, network devices and apps. Each one is translated into OCSF, the open security schema, so a sign-in looks the same whichever product recorded it. Logs it does not recognise are kept too."),
    ("Detect", "Sigma rules check every event as it arrives. They match single events, counts and sequences, such as many failed sign-ins followed by one success. The design target is five seconds from log to alert. No AI model is involved, so detection is fast and gives the same answer every time."),
    ("Group", "Related alerts join one case with a timeline. Your team opens one story instead of twenty separate alerts."),
    ("Investigate", "AI agents plan what to check, run searches and collect evidence, with the most severe cases first. They reach a verdict of attack, harmless or unsure. Any claim without an event behind it is removed before you see the case."),
    ("Decide", "You see the verdict, the evidence and the recommended next steps. Agree, overrule it or ask a follow-up question. The case and every step taken stay on record."),
]

GUARD = [
    ("Agents only read", "At launch they search and recommend. They cannot change your systems."),
    ("Logs are evidence, not orders", "Text inside a log is never treated as an instruction, even if an attacker wrote it to look like one."),
    ("A daily AI budget", "You decide how much AI may be used in a day. Severe cases go first, and the rest are marked as waiting."),
    ("Masking before the model", "Secrets and personal data can be hidden before any text reaches an AI model."),
    ("Detection without AI", "If the model is down, rules, alerts and search carry on."),
    ("One audit log", "Steps taken by people and by AI are recorded side by side."),
]

SIEM_EXPLORE = explore("Kognis SIEM", [
    ("siem-how-it-works.html", "How it works", "From the first log to a decision, step by step."),
    ("siem-features.html", "Features", "What arrives on launch day, in Pro and later."),
    ("siem-pricing.html", "Pricing", "Compare Standard, Pro and the edition for providers."),
    ("siem-faq.html", "FAQ", "The launch, setup, limits and your data."),
])

SIEM_CTA = lambda title, text, second: cta(title, text, ("Join the launch list", "siem.html#launch"), second)

HOW_MAIN = f"""  <main id="main">
    <section class="page page--split container" aria-labelledby="page-title">
{page_head("How Kognis SIEM works", "From a log line to a decision", f"Rules watch every event. AI investigates what they find. You make the call. Here is each step in Kognis SIEM, which launches on {DATE}.")}
      {ASK_PANEL}
    </section>

    <section class="section section--alt" aria-labelledby="flow-title">
      <div class="container">
        <h2 class="section__title" id="flow-title">The path of an alert</h2>
        <ol class="ruled ruled--steps">
{chr(10).join(f"          <li><h3>{t}</h3><p>{d}</p></li>" for t, d in FLOW)}
        </ol>
      </div>
    </section>

    <section class="section" aria-labelledby="guard-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="guard-title">What keeps the AI in line</h2>
          <p class="lede">These limits sit outside the AI model, so no clever text can talk it out of them.</p>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in GUARD)}
        </dl>
      </div>
    </section>

    <section class="section section--alt" id="onboarding" aria-labelledby="onboard-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="onboard-title">Up and running before lunch</h2>
          <p class="lede">No consultant, no cluster to design, no months of tuning before the first useful alert.</p>
        </div>
        <ol class="pipeline pipeline--four">
{pipeline(STEPS)}
        </ol>
      </div>
    </section>

{SIEM_CTA("See it on your own logs", f"SIEM Standard launches on {DATE}. We will email you the moment it is ready.", ("See all features", "siem-features.html"))}
  </main>"""

FEATURES_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis SIEM features", "Enterprise capability, end to end", "From the first log to the audit report. Each item shows when it arrives, so you can plan with no surprises.", f'''
        <ul class="when-key">
          <li><span class="when when--now">Launch day</span> in SIEM Standard, {SHORT}</li>
          <li><span class="when when--pro">Pro</span> in SIEM Pro, which follows the launch</li>
          <li><span class="when when--later">Roadmap</span> planned after that</li>
        </ul>''')}
      <h2 class="sr-only">Feature list</h2>
      <ul class="caps">
{features_html(CAPS, WHEN)}
      </ul>
    </section>

{SIEM_CTA("Need one of the Pro features?", "Founding customers get SIEM Pro first and help decide what we build next. Tell us what you need.", ("Compare editions", "siem-pricing.html"))}
  </main>"""

SIEM_PRICING_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis SIEM pricing", "Standard or Pro. Choose what fits.", 'Two editions for your own organisation. Run security for clients? See <a href="#providers">SIEM for providers (MSSP)</a>. Every edition includes encryption, the audit log, AI guardrails and security fixes. Safety is never a paid extra.')}
      <h2 class="sr-only">Editions</h2>
      <ul class="plans plans--two">
{chr(10).join(PLANS)}
      </ul>
    </section>

    <section class="section section--alt" id="ai-fabric" aria-labelledby="fabric-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="fabric-title">SIEM Pro connects to the AI Fabric</h2>
          <p class="lede">Kognis SIEM, Kognis Analyst and Kognis Tune work as one closed loop. SIEM Pro and SIEM for providers can connect to it. The AI Fabric licence is separate and is not included. SIEM Standard cannot connect. <a href="ai-fabric.html">See Kognis AI Fabric</a></p>
        </div>
        <ol class="pipeline pipeline--four">
{pipeline(FABRIC_STEPS)}
        </ol>
      </div>
    </section>

    <section class="section" aria-labelledby="limits-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="limits-title">Standard and Pro, side by side</h2>
        </div>
{table("What each edition covers may change before launch.", ["", "SIEM Standard", "SIEM Pro"], COMPARE)}
        <p class="pricing-note">You bring your own AI model account and pay that provider for what you use. More questions about the editions are answered in the <a href="siem-faq.html">Kognis SIEM FAQ</a>. Need help today? See <a href="pricing.html">Kognis Analyst pricing</a>.</p>
      </div>
    </section>

    <section class="section section--alt" id="providers" aria-labelledby="providers-title">
      <div class="container">
        <div class="section__head">
          <span class="eyebrow">For MSSPs and MDR teams</span>
          <h2 class="section__title" id="providers-title">SIEM for providers (MSSP)</h2>
          <p class="lede">Everything in SIEM Pro, plus what you need to run security for many clients. This edition is on the roadmap after Pro, so everything below is planned and may change.</p>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in PROVIDERS)}
        </dl>
        <p class="pricing-note">Priced by quote. It can connect to the AI Fabric, with a separate AI Fabric licence.</p>
        <p><a class="btn btn--primary" href="partners.html#apply">Talk to us</a></p>
      </div>
    </section>

{SIEM_CTA("Be there on day one", f"SIEM Standard launches on {DATE}. Join the launch list, or apply as a founding customer for Pro.", ("Read the FAQ", "siem-faq.html"))}
  </main>"""

SIEM_FAQ_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis SIEM FAQ", "Questions about Kognis SIEM", 'What to expect at launch, which editions there are and where your data goes. Still comparing? Read <a href="what-is-an-ai-native-siem.html">what an AI-native SIEM is and how to choose one</a>.')}
{faq_groups(FAQ)}
    </section>

{SIEM_CTA("Ready when it is?", f"Kognis SIEM launches on {DATE}.", ("See how it works", "siem-how-it-works.html"))}
  </main>"""


SIEM_MAIN = f"""  <main id="main">
    <section class="hero hero--siem container" aria-labelledby="siem-title">
      <div class="hero__content">
        <span class="eyebrow">Kognis SIEM, the AI-native SIEM</span>
        <h1 class="hero__title" id="siem-title">The SIEM that investigates for you.</h1>
        <p class="lede hero__lede">Kognis SIEM is AI native from day one. It collects your logs, detects attacks as they happen, and puts AI agents on the case before you open it.</p>
        {countdown()}
        <div class="hero__actions">
          <a class="btn btn--primary btn--lg" href="#launch">Join the launch list {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="assets/kognis-siem-launch.ics" download>{CAL} Add to calendar</a>{demo.hero_button("siem.html")}
        </div>
      </div>
      <div class="hero__visual">
        {CASE_PANEL}
      </div>
    </section>

    <section class="targets container" aria-label="Design targets">
      <dl class="targets__row">
{chr(10).join(f'        <div><dt>{n}</dt><dd>{t}</dd></div>' for n, t in TARGETS)}
      </dl>
      <p class="proof__caption">Design targets for the launch release.</p>
    </section>

    <section class="section section--alt" aria-labelledby="why-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="why-title">Built around AI, not retrofitted with it</h2>
          <p class="lede">Most SIEMs store logs and leave the thinking to you. Kognis SIEM does the first investigation itself, shows its work, and leaves the decision with your team.</p>
        </div>
        <ul class="value__grid">
{values(WHY)}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="versus-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="versus-title">What changes when you switch</h2>
        </div>
{table("A general comparison with older SIEM designs, not with any one product.", ["", "Traditional SIEM", "Kognis SIEM"], VERSUS)}
      </div>
    </section>

{SIEM_EXPLORE}

    <section class="section section--alt" id="launch" aria-labelledby="launch-title">
      <div class="container contact-layout">
        <div>
          <h2 class="section__title" id="launch-title">Be there on day one</h2>
          <p class="lede">Join the list and we will email you when Kognis SIEM launches on {DATE}. Want Pro? Founding customers get it first and help decide what we build next.</p>
{SIEM_FORM}
        </div>
        <aside class="contact-aside" aria-label="Other ways in">
          <div class="card">
            <h3 class="contact-aside__title">Need help today?</h3>
            <p class="contact-aside__text"><a href="soc-analyst.html">Kognis Analyst</a> is available now. It triages alerts inside the SIEM and EDR you already run, and its Community edition is free.</p>
          </div>
          <div class="card">
            <h3 class="contact-aside__title">Want AI to improve your rules?</h3>
            <p class="contact-aside__text"><a href="tune.html">Kognis Tune</a> will draft better detection rules from your triage results, and test them on past logs before you approve them. It is coming soon.</p>
          </div>
          <div class="card">
            <h3 class="contact-aside__title">Sell security?</h3>
            <p class="contact-aside__text">Offer Kognis products to your customers through the <a href="partners.html">Kognis partner program</a>.</p>
          </div>
        </aside>
      </div>
    </section>
  </main>"""


# -------------------------------------------------------- partners.html ----
TRACKS = [
    ("tag", "Refer", "Consultants, advisers and vCISOs", "Introduce a customer who needs a SIEM, an AI SOC analyst or better detection rules. We run the evaluation and the sale, and you stay the trusted adviser."),
    ("users", "Resell", "Resellers and IT service companies", "Sell Kognis licences beside your own services. You own the customer relationship, from first meeting to renewal."),
    ("shield", "Manage", "MSSPs and MDR teams", "Run Kognis for your clients. The MSSP edition of Kognis Analyst is available today, and SIEM for providers is on the roadmap."),
    ("code", "Integrate", "Security and IT vendors", "Connect your product to Kognis. Kognis Analyst and Kognis SIEM use the open OCSF schema, so your events fit a format customers already know."),
]

PLAYS = [
    ("Has a SIEM, but too many alerts", "Kognis Analyst, inside the tools they own", "SIEM Pro, when their SIEM contract is up for renewal"),
    ("Has no SIEM", f"SIEM Standard, from {SHORT}, for detection and AI investigation", "SIEM Pro, for cloud sources, high availability and compliance reports"),
    ("Has detection rules nobody has time to tune", "Kognis Analyst, to cut the triage work now", "Kognis Tune, when it launches"),
    ("Has an audit coming", "SIEM Pro, with compliance reports", "Your own audit and advisory services"),
    ("Wants to replace an old SIEM", "SIEM Pro, running beside it first", "Your migration and rule-tuning services"),
    ("Wants security run for them", "Your managed service, on the MSSP edition", "SIEM for providers, when it is released"),
]

P_STEPS = [
    ("chat", "Apply", "Tell us who your customers are and how you want to work with us."),
    ("users", "Meet", "We agree on the right track, your region and the commercial terms, in writing."),
    ("term", "Learn", "Install the free Community edition of Kognis Analyst yourself, and see it the way a customer will."),
    ("link", "Sell", "Bring your first customer. We join the call and help with the technical questions."),
]

P_FAQ = [
    ("Who can join?", "Resellers, consultants, managed security providers, IT service companies and security vendors, in any country. You need real customers and someone who can talk about security with them."),
    ("What will I earn?", "Margins and referral fees depend on the track, region and volume. We agree on them with you in writing before you sell anything."),
    ("Can I start before Kognis SIEM launches?", f"Yes. Kognis Analyst is available today, so you can start with it now and add Kognis SIEM from {DATE}."),
    ("Do I have to sell every product?", "No. Sell the one that fits. They solve different problems and work together, so many customers will have a reason to look at another one later."),
]

PARTNER_FORM = mailform("partner-form", "Kognis partner application", [
    NAME("pa"), MAIL("pa"), ORGN("pa"),
    select("pa-track", "Track", ["Refer", "Resell", "Manage", "Integrate", "Not sure yet"]),
    field("pa-region", "Country or region", auto="country-name", error="Please enter your country or region."),
    field("pa-about", "About your customers", "textarea", required=False, hint="Typical size, industry and the security products they use."),
], "Apply to be a partner")

PARTNERS_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="partners-title">
      <div class="page__head">
        <span class="eyebrow">Partner program</span>
        <h1 id="partners-title">Four products. One customer conversation.</h1>
        <p class="lede">Some customers need a SIEM. Some have one and too many alerts. Others have rules nobody maintains. Kognis gives you an answer for each, and a natural next sale.</p>
        <div class="download-hero">
          <a class="btn btn--primary btn--lg" href="#apply">Apply to be a partner {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="siem.html">See Kognis SIEM</a>
        </div>
      </div>
      <ul class="value__grid">
{chr(10).join(f'''          <li class="value__item" data-reveal>
            {svg(IC[i], "value__icon")}
            <h2 class="value__label">{t}</h2>
            <p class="value__who">{w}</p>
            <p class="value__text">{d}</p>
          </li>''' for i, t, w, d in TRACKS)}
      </ul>
    </section>

    <section class="section section--alt" aria-labelledby="plays-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="plays-title">Where to start, and what to add next</h2>
          <p class="lede">Match what you hear from the customer to the product to lead with.</p>
        </div>
{table(f"Kognis Analyst is available now. SIEM Standard launches {DATE}; SIEM Pro follows it. Kognis Tune is coming soon.", ["What the customer has", "Lead with", "Add later"], PLAYS)}
      </div>
    </section>

    <section class="section" aria-labelledby="p-steps-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="p-steps-title">From application to first sale</h2>
        </div>
        <ol class="pipeline pipeline--four">
{pipeline(P_STEPS)}
        </ol>
      </div>
    </section>

    <section class="section section--alt" id="apply" aria-labelledby="apply-title">
      <div class="container contact-layout">
        <div>
          <h2 class="section__title" id="apply-title">Join before the launch</h2>
          <p class="lede">Partners who join now can be ready to talk about Kognis SIEM on {DATE}.</p>
{PARTNER_FORM}
        </div>
        <div class="faq">
{faq_html(P_FAQ)}
        </div>
      </div>
    </section>
  </main>"""


# ------------------------------------------------- pricing piece ----
PRICING_NOTE = f"""      <p class="pricing-note">Looking for another product? See <a href="siem-pricing.html">Kognis SIEM pricing</a> and <a href="tune-pricing.html">Kognis Tune pricing</a>.</p>"""


# ------------------------------------------------------- structured data ----
def faq_ld(groups):
    """Questions as structured data. Links inside answers become plain text."""
    return json.dumps({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}}
        for _, items in groups for q, a in items]}, ensure_ascii=False, separators=(",", ":"))


def siem_ld():
    return (f'{{"@type":"SoftwareApplication","@id":"{DOMAIN}/siem.html#software","name":"Kognis SIEM",'
            f'"applicationCategory":"SecurityApplication","applicationSubCategory":"SIEM","operatingSystem":"Linux",'
            f'"url":"{DOMAIN}/siem.html","publisher":{{"@id":"{DOMAIN}/#org"}},'
            f'"description":"An AI-native SIEM that collects logs, detects attacks in real time and investigates alerts with AI agents. In development, launching {DATE}. Editions: Standard, Pro and for providers (MSSP).",'
            f'"offers":{{"@type":"AggregateOffer","priceCurrency":"USD","lowPrice":"{STANDARD_FROM}","availability":"https://schema.org/PreOrder","url":"{DOMAIN}/siem-pricing.html"}}}}')
