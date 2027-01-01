"""Kognis Tune: tune.html and the loop that ties the three products together.
Used by build_site.py.

Tune has no public download yet. When it does, change STATUS (the label in the
menu, on the home page and on the Tune pages), AVAILABILITY, STOCK and BUTTON,
and run build_site.py. The Community limits match editions.py in kognis-tune.

GCS, 2027-01-01: no community edition (Tune or Analyst) connects to another
Kognis product. Kognis SIEM was the only SIEM of Tune Community, so which SIEM
it works with is now undecided: see FREE_SIEM."""
from siem_pages import (ARROW, DOMAIN, IC, MAIL, NAME, ORGN, cta, explore, faq_groups, faq_ld, field, mailform,
                        page_head, plan, svg, table, values)
import demo_page as demo

STATUS = "Coming soon"
AVAILABILITY = "Kognis Tune is coming soon. Leave your details and we will email you when it is ready to download."
STOCK = "https://schema.org/PreOrder"
BUTTON = ("Join the waiting list", "tune.html#ask")

PRO_PRICE = 49       # US dollars a month, set by GCS 2026-12-27
FREE_RULES = 5       # new rules switched on
FREE_DRAFTS = 5      # AI drafts a day
FREE_HISTORY = "7 days"
PRO_HISTORY = "30 days"
FREE_SIEM = "To be confirmed before release"  # never Kognis SIEM
NOT_CONNECTED = "Community editions do not connect to other Kognis products."

IC = dict(IC, **{
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
    "pen": '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
    "clock": '<path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4M12 8v4l3 2"/>',
    "back": '<path d="M4 9h10a6 6 0 0 1 0 12h-3"/><path d="M8 5L4 9l4 4"/>',
})

# Thirty illustrative days: alerts from noise before, noise after, real attacks.
BEFORE = [14, 17, 13, 15, 18, 9, 8, 16, 19, 15, 14, 17, 8, 9, 15, 18, 16, 20, 17, 9, 7, 16, 15, 18, 14, 19, 9, 8, 17, 16]
AFTER = [1, 2, 0, 1, 1, 0, 1, 2, 1, 1, 0, 2, 0, 1, 1, 1, 2, 1, 0, 1, 0, 1, 2, 1, 1, 1, 0, 0, 1, 1]
REAL = {8: 2, 17: 3, 25: 1}


def _bars():
    out, w, k = [], 10, 4.4
    for d, (b, a) in enumerate(zip(BEFORE, AFTER)):
        r, x = REAL.get(d, 0), d * 14 + 2
        rh = r * k
        out.append(f'<rect class="tb-was" x="{x}" y="{104 - rh - b * k:.1f}" width="{w}" height="{b * k:.1f}"/>')
        if a:
            out.append(f'<rect class="tb-now" x="{x}" y="{104 - rh - a * k:.1f}" width="{w}" height="{a * k:.1f}"/>')
        if r:
            out.append(f'<rect class="tb-real" x="{x}" y="{104 - rh:.1f}" width="{w}" height="{rh:.1f}"/>')
    return f'<svg viewBox="0 0 422 106" aria-hidden="true">{"".join(out)}<path class="tb-base" d="M0 104.5h422"/></svg>'


_real = sum(REAL.values())
PANEL = f"""<figure class="casefile tunefile" data-hero-anim>
          <div class="casefile__bar"><span>Rule change 27</span><span>ATT&amp;CK T1110, Brute Force</span></div>
          <p class="casefile__title">Failed sign-ins: leave out one backup job</p>
          <pre class="tunefile__diff"><code>  selection:
    EventID: 4625
<ins>+ filter_backup:
+   TargetUserName: svc-backup
+   IpAddress: 10.20.4.11</ins>
<del>- condition: selection</del>
<ins>+ condition: selection and not filter_backup</ins></code></pre>
          <div class="tunefile__test">
            <p><strong>Tested on the last 30 days</strong></p>
            {_bars()}
            <dl><div><dt>{sum(BEFORE) + _real}</dt><dd>alerts before</dd></div><div><dt>{sum(AFTER) + _real}</dt><dd>alerts after</dd></div><div class="is-real"><dt>{_real} of {_real}</dt><dd>real attack alerts kept</dd></div></dl>
          </div>
          <div class="casefile__verdict"><p><strong>Waiting for your approval.</strong> You can roll it back at any time.</p></div>
          <figcaption>Illustrative example. Grey outlines are the alerts the old rule raised.</figcaption>
        </figure>"""

LOOP = [
    ("siem.html", "Kognis SIEM", "detects", "Rules check every event and raise an alert."),
    ("soc-analyst.html", "Kognis Analyst", "investigates", "Each alert gets a verdict: a real threat or a false alarm."),
    ("tune.html", "Kognis Tune", "improves", "Those verdicts become better rules, so the next alert is worth reading."),
]


def loop(here="", level="h3"):
    items = "\n".join(f"""          <li class="loop__step">
            <{level} class="loop__name">{n if h == here else f'<a href="{h}">{n}</a>'} <span>{v}</span></{level}>
            <p>{t}</p>
          </li>""" for h, n, v, t in LOOP)
    return f"""        <ol class="loop">
{items}
        </ol>
        <p class="loop__back">{svg(IC["back"])} The better rule goes back to the start, once a person approves it.</p>
        <p class="pricing-note">This closed loop is the <a href="ai-fabric.html">Kognis AI Fabric</a>. SIEM Pro and SIEM for providers can connect to it, with a separate AI Fabric licence. SIEM Standard cannot. {NOT_CONNECTED}</p>"""


HOW = [
    ("list", "It learns from triage",
     "Tune studies the false alarms and real incidents your team has closed. It finds the users, processes and computers that make the noise."),
    ("pen", "It writes and tunes rules",
     "It drafts exclusions and new detection rules in your SIEM's own language. Each comes with a plain-English explanation."),
    ("clock", "It proves the change first",
     "Every change is tested on your past alerts or logs, so you see the drop in alerts before you decide."),
    ("shield", "You approve, and you can undo",
     "Nothing reaches your SIEM until a person approves it, in one click. If you change your mind, roll it back instantly."),
]

FAQ = [
    ("The product", [
        ("What is detection engineering?", "It is the work of writing, testing and maintaining the rules that spot attacks. Good rules catch real threats without burying the team in false alarms. The work is never finished, because your systems and the attackers both keep changing."),
        ("Will tuning make us miss real attacks?", "That is the risk with any exclusion, so every change is tested on past alerts or logs before you approve it. A change that would hide a confirmed attack is blocked. If a change turns out to be wrong, you roll it back."),
        ("Can it change rules by itself?", "No. Tune proposes and a person approves. Nothing reaches your SIEM without that approval."),
        ("When can I get it?", AVAILABILITY),
    ]),
    ("Your SIEM", [
        ("Which SIEMs does it work with?", f"Tune Pro works with Kognis SIEM Pro, Splunk Enterprise Security, Microsoft Sentinel, Elastic Security, Google SecOps and IBM QRadar. {NOT_CONNECTED} We will confirm which SIEM Tune Community works with before it is released."),
        ("Does Tune Community connect to Kognis SIEM or Kognis Analyst?", "No. Community editions are made to be used alone. Tune Pro can connect to Kognis SIEM Pro and Kognis Analyst."),
        ("Do I need Kognis Analyst?", 'No, it is optional. Tune learns from alerts your team has closed. Tune Pro can also learn from the verdicts of a paid edition of <a href="soc-analyst.html">Kognis Analyst</a>.'),
        ("Does it work the same way on every SIEM?", 'It does the most on Kognis SIEM. On the other SIEMs, new rules cover started programs, network connections and DNS lookups. On QRadar, Tune shows you what to change and you make the change by hand. The <a href="tune-features.html#siems">SIEM table</a> has the details.'),
        ("Which rule language does it write?", "The one your SIEM uses: Sigma for Kognis SIEM, SPL for Splunk, KQL for Sentinel, EQL for Elastic and YARA-L 2.0 for Google SecOps."),
    ]),
    ("Price and limits", [
        ("Is Tune Community really free?", f"Yes. It has no time limit. You can switch on {FREE_RULES} new rules of your own and ask for {FREE_DRAFTS} AI drafts a day. Tuning proposals, approval and rollback are included."),
        ("What does Tune Pro cost?", f"${PRO_PRICE} a month. It works with six SIEMs, can connect to Kognis SIEM Pro and Kognis Analyst, removes the limits on new rules and AI drafts, and learns from {PRO_HISTORY} of history instead of {FREE_HISTORY}."),
        ("Is the AI model included?", "No, and using AI is optional. You can connect your own Claude account and pay that provider for what you use, or run a local model through a server such as Ollama."),
    ]),
    ("Setup and your data", [
        ("Where does it run?", "On your own computer or server, with Docker or with Python 3.11 or newer."),
        ("Where does my data go?", "Tune keeps its data on your own machine and encrypts the SIEM passwords and keys you give it. If you connect a cloud AI model, rule descriptions and details of confirmed attacks, such as command lines and computer names, are sent to it. With a local model, they stay with you."),
    ]),
]

# name, Community, Pro
LIMITS = [
    ("Price", "$0", f"${PRO_PRICE} a month"),
    ("SIEMs", FREE_SIEM, "Kognis SIEM Pro, Splunk ES, Microsoft Sentinel, Elastic Security, Google SecOps, IBM QRadar"),
    ("New rules switched on", str(FREE_RULES), "No limit"),
    ("AI drafts from your own words", f"{FREE_DRAFTS} a day", "No limit"),
    ("History it learns from", FREE_HISTORY, PRO_HISTORY),
    ("Tuning proposals for noisy rules", "Included", "Included"),
    ("Tests on past alerts or logs", "Included", "Included"),
    ("Approval, change history and rollback", "Included", "Included"),
    ("Connection to other Kognis products", "&mdash;", "Kognis SIEM Pro and Kognis Analyst"),
]

PLANS = [
    plan(STATUS, "Tune Community", "$0", "Free to use, no time limit", "For trying rule tuning on its own.",
         ["Tuning proposals for noisy rules", f"{FREE_RULES} new rules of your own", f"{FREE_DRAFTS} AI drafts a day",
          f"Learns from {FREE_HISTORY} of history", "Approval and rollback", "Used alone: no connection to other Kognis products"],
         BUTTON[0], BUTTON[1], False, "No credit card"),
    plan(STATUS, "Tune Pro", f"${PRO_PRICE}", "a month", "For teams that write rules every week, or want Tune to work with their other tools.",
         ["Everything in Community, without its limits", "Connects to Kognis SIEM Pro and Kognis Analyst", "Splunk ES, Microsoft Sentinel and Elastic Security", "Google SecOps and IBM QRadar",
          "New rules and AI drafts without a limit", f"Learns from {PRO_HISTORY} of history"],
         BUTTON[0], BUTTON[1], True, "Your own AI model account is optional"),
]

SIEMS = [
    ("Kognis SIEM Pro", "Adds an exception or changes the rule", "Sigma", "Pro"),
    ("Splunk Enterprise Security", "Changes the search", "SPL", "Pro"),
    ("Microsoft Sentinel", "Changes the query", "KQL", "Pro"),
    ("Elastic Security", "Adds an exception", "EQL", "Pro"),
    ("Google SecOps", "Adds an exclusion", "YARA-L 2.0", "Pro"),
    ("IBM QRadar", "Shows you what to change by hand", "Not available", "Pro"),
]

FEATURES = [
    ("Noise report", "Shows which rules cause the most false alarms, and the users, processes and computers behind them."),
    ("Targeted exclusions", "Leaves out the one backup job or scanner that makes the noise, and nothing wider."),
    ("New detection rules", "Describe what you want to catch in plain words and get a draft rule. With Kognis SIEM Pro, Tune Pro also drafts rules from confirmed attacks."),
    ("Rules in your SIEM's own language", "The output is a normal rule your team can read, edit and keep."),
    ("Plain-English explanations", "Every proposal says what changes and why, with the MITRE ATT&amp;CK technique where the rule names one."),
    ("Tests before approval", "Shows alerts before and after the change. A change that would hide a confirmed attack is blocked."),
    ("Rule health check", "Finds rules that report errors or never raise an alert."),
    ("Approval and rollback", "One click to approve, and one to undo. On QRadar, both are done by hand."),
]

STEPS = [
    ("Connect", "Point Tune at your SIEM. With Tune Pro, you can connect Kognis Analyst too."),
    ("Learn", "Tune reads the alerts your team has closed as false alarms or real incidents, and finds what the false alarms have in common."),
    ("Draft", "It writes a narrow change that removes the noise, in your SIEM's own rule language, and explains it in plain English."),
    ("Test", "It runs the change against past alerts or logs and shows the count before and after. Anything that would hide a confirmed attack is blocked."),
    ("Approve", "A person reads the change and approves it. Only then does it reach the SIEM."),
    ("Watch, or undo", "Every change stays in the history, and you can roll it back."),
]

FORM = mailform("tune-form", "Kognis Tune enquiry", [
    NAME("tu"), MAIL("tu"), ORGN("tu"),
    field("tu-siem", "Which SIEM do you run?", required=False),
    field("tu-noise", "Which rule wastes the most of your time?", "textarea", required=False, hint="A sentence is enough."),
], "Join the waiting list")

TITLE = "Kognis Tune: AI SIEM Rule Tuning, Detection Engineering"
DESC = "AI detection engineering that turns alert triage into better SIEM rules. Cut false positives, backtest every change and approve it in one click."

TUNE_MAIN = f"""  <main id="main">
    <section class="hero hero--siem container" aria-labelledby="tune-title">
      <div class="hero__content">
        <span class="eyebrow">Kognis Tune, AI detection engineering</span>
        <h1 class="hero__title" id="tune-title">Fix the rule, not just the alert.</h1>
        <p class="lede hero__lede">Kognis Tune turns the outcome of every triaged alert into sharper detection rules. The noise goes down, the real threats stay, and you approve every change.</p>
        <p class="tune__status">{STATUS}. Free Community edition, and Pro at ${PRO_PRICE} a month.</p>
        <div class="hero__actions">
          <a class="btn btn--primary btn--lg" href="#ask">{BUTTON[0]} {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="tune-pricing.html">See pricing</a>{demo.hero_button("tune.html")}
        </div>
      </div>
      <div class="hero__visual">
        {PANEL}
      </div>
    </section>

    <section class="section section--alt" id="how" aria-labelledby="how-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="how-title">Closing a false alarm does not stop the next one</h2>
          <p class="lede">The rule that raised it is still there, and it will fire again tomorrow. Tune goes back to the rule.</p>
        </div>
        <ul class="value__grid">
{values(HOW, IC)}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="loop-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="loop-title">The missing half of the loop</h2>
          <p class="lede">Most teams investigate alerts in one place and maintain rules in another, so the lessons rarely travel. Kognis Tune connects the two halves. Tune Pro works with Kognis Analyst, Kognis SIEM Pro and five other SIEMs.</p>
        </div>
{loop("tune.html")}
      </div>
    </section>

{explore("Kognis Tune", [
    ("tune-how-it-works.html", "How it works", "From a false alarm to a better rule, step by step."),
    ("tune-features.html", "Features", "What it does, and what it can do on each SIEM."),
    ("tune-pricing.html", "Pricing", f"Free Community edition, and Pro at ${PRO_PRICE} a month."),
    ("tune-faq.html", "FAQ", "SIEMs, limits, AI models and your data."),
])}

    <section class="section section--alt" id="waiting-list" aria-labelledby="tune-ask-title">
      <div class="container split-ask">
        <div>
          <h2 class="section__title" id="tune-ask-title">Be first to try it</h2>
          <p class="lede">{AVAILABILITY}</p>
          <p>You do not have to wait to cut the noise. <a href="soc-analyst.html">Kognis Analyst</a> triages false alarms today.</p>
          <p>To start by hand, read <a href="reduce-siem-false-positives.html">how to reduce SIEM false positives</a>.</p>
        </div>
        <div id="ask">
{FORM}
        </div>
      </div>
    </section>
  </main>"""


TUNE_CTA = lambda title, text, second: cta(title, text, BUTTON, second)

TUNE_HOW_MAIN = f"""  <main id="main">
    <section class="page page--split container" aria-labelledby="page-title">
{page_head("How Kognis Tune works", "From a false alarm to a better rule", "Tune learns from the alerts you have already closed, writes the change and tests it. You decide whether it goes live.")}
      {PANEL}
    </section>

    <section class="section section--alt" aria-labelledby="steps-title">
      <div class="container">
        <h2 class="section__title" id="steps-title">The path of a rule change</h2>
        <ol class="ruled ruled--steps">
{chr(10).join(f"          <li><h3>{t}</h3><p>{d}</p></li>" for t, d in STEPS)}
        </ol>
      </div>
    </section>

    <section class="section" aria-labelledby="loop-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="loop-title">Where it fits with the other products</h2>
        </div>
{loop("tune.html")}
      </div>
    </section>

{TUNE_CTA("See it on your own rules", AVAILABILITY, ("See all features", "tune-features.html"))}
  </main>"""

TUNE_FEATURES_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis Tune features", "Everything a rule needs to stay useful", "Find the noise, write the fix, test it and undo it if you must.")}
      <h2 class="sr-only">Feature list</h2>
      <dl class="ruled">
{chr(10).join(f"        <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in FEATURES)}
      </dl>
    </section>

    <section class="section section--alt" id="siems" aria-labelledby="siems-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="siems-title">What it does on each SIEM</h2>
        </div>
{table("Outside Kognis SIEM, new rules cover started programs, network connections and DNS lookups.", ["SIEM", "How it removes noise", "Language of new rules", "Edition"], SIEMS)}
      </div>
    </section>

{TUNE_CTA("Which rule wastes your time?", AVAILABILITY, ("Compare editions", "tune-pricing.html"))}
  </main>"""

TUNE_PRICING_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis Tune pricing", f"Free to start. Pro is ${PRO_PRICE} a month.", "Both editions propose changes, test them, wait for your approval and let you roll back.")}
      <h2 class="sr-only">Editions</h2>
      <ul class="plans plans--two">
{chr(10).join(PLANS)}
      </ul>
    </section>

    <section class="section section--alt" aria-labelledby="limits-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="limits-title">Community and Pro, side by side</h2>
        </div>
{table("Prices are in US dollars.", ["", "Tune Community", "Tune Pro"], LIMITS)}
        <p class="pricing-note">AI is optional. If you connect a cloud AI model, you pay that provider for what you use. See also <a href="pricing.html">Kognis Analyst pricing</a> and <a href="siem-pricing.html">Kognis SIEM pricing</a>.</p>
      </div>
    </section>

{TUNE_CTA("Be first to try it", AVAILABILITY, ("Read the FAQ", "tune-faq.html"))}
  </main>"""

TUNE_FAQ_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis Tune FAQ", "Questions about Kognis Tune", 'What it changes, which SIEMs it works with and what it costs. New to the subject? Read <a href="reduce-siem-false-positives.html">how to reduce SIEM false positives</a>.')}
{faq_groups(FAQ)}
    </section>

{TUNE_CTA("Ready when it is?", AVAILABILITY, ("See how it works", "tune-how-it-works.html"))}
  </main>"""


def tune_ld():
    offer = lambda name, price: (f'{{"@type":"Offer","name":"{name}","price":"{price}","priceCurrency":"USD",'
                                 f'"availability":"{STOCK}","url":"{DOMAIN}/tune-pricing.html"')
    month = f',"priceSpecification":{{"@type":"UnitPriceSpecification","price":"{PRO_PRICE}","priceCurrency":"USD","unitText":"month","billingDuration":"P1M"}}'
    return (f'{{"@type":"SoftwareApplication","@id":"{DOMAIN}/tune.html#software","name":"Kognis Tune",'
            f'"applicationCategory":"SecurityApplication","applicationSubCategory":"Detection engineering and SIEM rule tuning",'
            f'"url":"{DOMAIN}/tune.html","featureList":"{"; ".join(a for a, _ in FEATURES)}","publisher":{{"@id":"{DOMAIN}/#org"}},"description":"{DESC}",'
            f'"offers":[{offer("Kognis Tune Community", 0)}}},{offer("Kognis Tune Pro", PRO_PRICE)}{month}}}]}}')


# file, breadcrumb, title, description, social line, body. Used by build_site.py.
SUBPAGES = [
    ("tune-how-it-works.html", "How it works", "How AI SIEM Rule Tuning Works, Step by Step | Kognis Tune",
     "See how Kognis Tune turns closed alerts into better SIEM rules: it finds the noise, drafts the change, tests it on past data and waits for your approval.",
     "From a false alarm to a better rule.", TUNE_HOW_MAIN),
    ("tune-features.html", "Features", "Kognis Tune Features: Rules for Splunk, Sentinel, Elastic",
     "Kognis Tune features by SIEM: noise reports, targeted exclusions, AI-drafted rules and testing for Splunk, Sentinel, Elastic, Google SecOps and QRadar.",
     "Find the noise, write the fix, test it and undo it if you must.", TUNE_FEATURES_MAIN),
    ("tune-pricing.html", "Pricing", f"Kognis Tune Pricing: Free Edition, Pro at ${PRO_PRICE} a Month",
     f"Kognis Tune pricing. A free Community edition to use on its own, and Pro at ${PRO_PRICE} a month for Kognis SIEM Pro, Splunk, Sentinel, Elastic, Google SecOps and QRadar.",
     f"Free to start. Pro is ${PRO_PRICE} a month.", TUNE_PRICING_MAIN),
    ("tune-faq.html", "FAQ", "Kognis Tune FAQ: SIEMs, Pricing, AI Models and Data",
     "Answers about Kognis Tune: which SIEMs it works with, what the free edition includes, whether it can hide real attacks, and where your data goes.",
     "What it changes, which SIEMs it works with and what it costs.", TUNE_FAQ_MAIN),
]
