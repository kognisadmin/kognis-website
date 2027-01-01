"""Kognis AI Fabric: ai-fabric.html and its pages. The flagship: it joins Kognis
SIEM, Kognis Analyst and Kognis Tune. Used by build_site.py.

GCS, 2026-12-31: SIEM Pro and SIEM for providers can connect to it, SIEM Standard
cannot, and its licence is separate and never included in another edition. A
person approves every rule change, so never write that it changes rules alone.
"built" means that the product code does it today (checked 2026-12-31 in
kognis-tune). Everything else stays "planned" until the product team confirms."""
import math

from siem_pages import (ARROW, DOMAIN, IC, MAIL, NAME, ORGN, cta, explore, faq_groups, features_html, field, mailform,
                        page_head, pipeline, plan, select, svg, table, values)

STATUS = "Launches Feb 2027"
AVAILABILITY = "Kognis AI Fabric launches in February 2027. Ask for a demo and we will show you what works today and what comes next."
BUTTON = ("Ask for a demo", "ai-fabric.html#ask")
LICENCE = "It connects to SIEM Pro and SIEM for providers, with its own licence. SIEM Standard cannot connect, and neither can the Community editions of Kognis Analyst and Kognis Tune."

IC = dict(IC, **{
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "clock": '<path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4M12 8v4l3 2"/>',
})

PANEL = """<figure class="casefile tunefile" data-hero-anim>
          <div class="casefile__bar"><span>Your command</span><span>Kognis AI Fabric</span></div>
          <p class="casefile__title">&ldquo;Tell me when anyone is made an administrator on a server.&rdquo;</p>
          <pre class="tunefile__diff"><code><ins>+ title: User added to local administrators
+ detection:
+   selection:
+     EventID: 4732
+     TargetSid: S-1-5-32-544
+   condition: selection</ins></code></pre>
          <div class="tunefile__test">
            <p><strong>Tested on the last 30 days</strong></p>
            <dl><div><dt>4</dt><dd>alerts it would have raised</dd></div><div class="is-real"><dt>1 of 1</dt><dd>known attack found</dd></div></dl>
          </div>
          <div class="casefile__verdict"><p><strong>Waiting for your approval.</strong> You can roll it back at any time.</p></div>
          <figcaption>Illustrative example. A sentence becomes a tested rule.</figcaption>
        </figure>"""

# The loop, drawn: (label, label x, label y, what is happening). The stops sit on a
# ring at 72-degree steps from the top, in step with the CSS in components.css.
STOPS = [
    ("You say it", 260, 24, "&ldquo;Tell me when anyone is made an administrator.&rdquo;"),
    ("Tune proves it", 472, 132, "Rule written. Tested on 30 days of your own logs."),
    ("You approve", 385, 408, "One click from a person. Nothing goes live without it."),
    ("SIEM detects", 135, 408, "The new rule is on, checking every event."),
    ("Analyst learns", 48, 132, "Verdict in. The next rule starts smarter."),
]


def stage():
    at = [(260 + 150 * math.sin(math.radians(72 * i)), 225 - 150 * math.cos(math.radians(72 * i))) for i in range(5)]
    threads = "".join(f'<path class="fabric__thread" d="M{at[i][0]:.0f} {at[i][1]:.0f}L{at[(i + 2) % 5][0]:.0f} {at[(i + 2) % 5][1]:.0f}"/>' for i in range(5))
    stops = "".join(f'<g style="--i:{i}"><circle class="fabric__halo" cx="{x:.0f}" cy="{y:.0f}" r="17"/><circle class="fabric__dot" cx="{x:.0f}" cy="{y:.0f}" r="17"/>'
                    f'<text x="{s[1]}" y="{s[2]}">{s[0]}</text></g>' for i, (s, (x, y)) in enumerate(zip(STOPS, at)))
    says = "".join(f'<li style="--i:{i}">{s[3]}</li>' for i, s in enumerate(STOPS))
    return f"""<div class="fabric" data-fabric>
          <svg viewBox="-30 0 580 430" role="img" aria-label="A loop with five stops: you say it, Kognis Tune proves it, you approve it, Kognis SIEM detects, and Kognis Analyst learns. Then it starts again.">
            <circle class="fabric__ring" cx="260" cy="225" r="150"/>{threads}
            <g class="fabric__comet"><path class="fabric__tail" d="M{260 - 150 * math.sin(0.6):.1f} {225 - 150 * math.cos(0.6):.1f}A150 150 0 0 1 260 75"/><circle class="fabric__head" cx="260" cy="75" r="6"/></g>
            {stops}
            <g class="fabric__mark"><rect x="222" y="187" width="76" height="76" rx="19" fill="#d7261e"/><path d="M250.5 206V244M250.5 225L275.8 206M250.5 225L275.8 244" fill="none" stroke="#ffffff" stroke-width="9.5" stroke-linecap="round"/></g>
          </svg>
          <ul class="fabric__says">{says}</ul>
          <button class="fabric__pause" type="button" hidden>Pause animation</button>
        </div>"""


POINTS = [
    "No query language. Just say what worries you.",
    "Known attacks stay caught. It refuses any change that would hide one in the tested logs.",
    "You hold the switch. Nothing changes until a person approves.",
]


def band(tag, ident, primary, second):
    """The flagship, full width and dark. The same on the home page and its own."""
    return f"""    <section class="section section--dark fabric-band" id="{ident}" aria-labelledby="{ident}-title">
      <div class="container fabric-band__inner">
        <div>
          <span class="eyebrow">Kognis AI Fabric, our flagship</span>
          <{tag} class="fabric-band__title" id="{ident}-title">Tell it once. Your whole defence learns.</{tag}>
          <p class="lede">Turn plain English into protection. Say what worries you, and Kognis AI Fabric writes the rule, proves it on your own logs and puts it to work when you approve. Every verdict makes the next one sharper.</p>
          <ul class="ticks">{"".join(f"<li>{p}</li>" for p in POINTS)}</ul>
          <p class="tune__status">{STATUS}. Pro, Enterprise and MSSP editions.</p>
          <div class="hero__actions">
            <a class="btn btn--primary btn--lg" href="{primary[1]}">{primary[0]} {ARROW}</a>
            <a class="btn btn--secondary btn--lg" href="{second[1]}">{second[0]}</a>
          </div>
        </div>
        {stage()}
      </div>
    </section>"""


BEFORE_AFTER = [
    ("A new threat worries you", "Ask for a rule, and wait for someone who knows the query language", "Type one sentence and see the rule"),
    ("Will the rule work?", "Switch it on and find out", "See it run on your own past logs first"),
    ("Cutting noise", "Hope that the change hides nothing important", "A change that hides a confirmed attack in the tested logs is refused"),
    ("After an attack", "Write a report", "Get a drafted rule for what nobody noticed"),
    ("Old exceptions", "Often stay for years, forgotten", "End by themselves"),
]

STEPS = [
    ("chat", "Say it", "Type what you want to catch, or what you want to stop hearing about, in plain English."),
    ("code", "Prove it", "Kognis Tune writes the rule and runs it on your own past logs before anyone decides."),
    ("shield", "Approve it", "A person reads the result and approves in one click. Kognis SIEM starts using the rule."),
    ("search", "Watch it", "Kognis Analyst investigates what the rule raises. Its verdicts feed the next improvement."),
]

WHY = [
    ("chat", "Defences that follow plain English",
     "The person who knows the risk can describe it. No query language, no ticket to another team."),
    ("lock", "Known attacks stay visible",
     "If a change would hide an attack your team has confirmed in the tested logs, the AI Fabric refuses it. Even an administrator cannot approve it."),
    ("eye", "It learns from what got through",
     "When a confirmed attack left traces that no rule looked at, it drafts the missing rule and shows you the evidence."),
    ("clock", "Exceptions that end by themselves",
     "An exception for a noisy job lasts 90 days unless you choose otherwise. Old blind spots do not pile up."),
]

TRUST = [
    ("Runs on your own servers", "The products it joins can run where you install them."),
    ("Choose the AI model", "Use your own cloud account, or a local model that stays on your network."),
    ("Names and passwords hidden first", "Passwords, and personal data it recognises, are replaced before a question goes to a cloud model."),
    ("A sealed history", "Each entry is linked to the one before it, so a quiet edit shows."),
]

WHEN = {"now": "Built", "later": "Planned"}
CAPS = [
    ("Command", "chat", [
        ("now", "Detection rules from plain English"), ("now", "A plain-English reason for every change"),
        ("later", "One command box across all three products"), ("later", "Ask what a rule protects, and what nothing protects yet")]),
    ("Prove", "code", [
        ("now", "Tests on up to 30 days of your own logs"), ("now", "Refuses a change that hides a confirmed attack"),
        ("now", "Refuses a new rule that would flood your team"), ("later", "Attack memory: every confirmed attack becomes a permanent test")]),
    ("Improve", "eye", [
        ("now", "Finds the users, programs and computers behind the noise"), ("now", "Drafts rules for attacks that no rule noticed"),
        ("now", "Finds rules that are broken or can never match"), ("later", "Kognis Analyst investigates alerts from Kognis SIEM"), ("later", "Watches each new rule and suggests undoing it if it misbehaves")]),
    ("Control", "shield", [
        ("now", "One-click approval by a person, and one-click rollback"), ("now", "Exceptions that end by themselves"),
        ("now", "A sealed history of who decided what"), ("later", "Two people to approve changes to critical rules")]),
    ("Private AI", "term", [
        ("now", "Your own cloud AI account, or a local model"), ("now", "Passwords and personal data hidden from cloud AI"),
        ("later", "Full use on a network with no internet")]),
    ("Service providers", "stack", [
        ("later", "One command, tested on each client separately"), ("later", "Lessons shared between clients, never their logs"),
        ("later", "Proof-of-improvement reports in your brand")]),
]

ALL = "Included"
COMPARE = [
    ("Made for", "One organisation", "Large or regulated organisations", "MSSPs and MDR teams"),
    ("Connects to", "SIEM Pro", "SIEM Pro; several sites planned", "SIEM for providers"),
    ("Price", "By quote", "By quote", "By quote, per client"),
    ("Rules from plain English", ALL, ALL, ALL),
    ("Tests on your own logs, and the known-attack lock", ALL, ALL, ALL),
    ("Approval, rollback and sealed history", ALL, ALL, ALL),
    ("AI model", "Your cloud account, or local", "Your cloud account, or local", "Your cloud account, or local"),
    ("Watch after each change", "Planned", "Planned", "Planned"),
    ("Logs used for testing", "30 days", "Up to 1 year (planned)", "Up to 1 year (planned)"),
    ("Attack memory", "&mdash;", "Planned", "Planned, per client"),
    ("Approval by two people for critical rules", "&mdash;", "Planned", "Planned, set per client"),
    ("Network with no internet", "&mdash;", "Planned", "Planned"),
    ("One command for many clients", "&mdash;", "&mdash;", "Planned"),
    ("Lessons shared without sharing logs", "&mdash;", "&mdash;", "Planned"),
    ("Reports in your brand", "&mdash;", "&mdash;", "Planned"),
    ("Support", *["Agreed response time and a named contact"] * 3),
]

PLANS = [
    plan("Start here", "AI Fabric Pro", "By quote", "for one organisation", "For teams that want their defences to keep improving.",
         ["Connects to SIEM Pro", "Detection rules from plain English", "Every change tested on 30 days of your logs", "Known attacks cannot be hidden", "One-click approval and rollback"],
         *BUTTON, False, "Licensed separately from Kognis SIEM"),
    plan("Most complete", "AI Fabric Enterprise", "By quote", "for large or regulated organisations", "For teams with several sites, auditors or closed networks.",
         ["Everything in Pro", "Several SIEM Pro sites together (planned)", "Attack memory: past attacks become permanent tests (planned)", "Two people approve critical changes (planned)", "Works with no internet (planned)"],
         *BUTTON, True, "Licensed separately from Kognis SIEM"),
    plan("For providers", "AI Fabric MSSP", "By quote", "per client", "For providers who protect many clients.",
         ["Everything in Enterprise", "Connects to SIEM for providers", "One command, tested on each client (planned)", "Lessons shared, never logs (planned)", "Reports in your brand (planned)"],
         *BUTTON, False, "Licensed separately from Kognis SIEM"),
]

FAQ = [
    ("The product", [
        ("What is Kognis AI Fabric?", "It joins Kognis SIEM, Kognis Analyst and Kognis Tune in one loop. You describe a change in plain English. It becomes a tested rule, a person approves it, the SIEM runs it, and the Analyst investigates what it raises."),
        ("How is it different from Kognis Tune?", "Kognis Tune improves rules, and you can use it alone. The AI Fabric joins it to the SIEM and the Analyst, so a decision in one product improves the others."),
        ("Can it change my defences by itself?", "No. It proposes and tests. A person approves every rule change, and can roll it back."),
        ("Can it hide a real attack?", "Each change is tested on your recent logs first. If it would hide an attack your team confirmed in that period, it cannot be approved. The test only knows the attacks found in those logs, so your team still reads each change."),
        ("What works today?", 'Each item on the <a href="ai-fabric-features.html">features page</a> says whether it is built or planned.'),
    ]),
    ("Licences", [
        ("Which editions are there?", "Three. Pro is for one organisation, Enterprise for large or regulated ones, and MSSP for providers with many clients."),
        ("Does Kognis SIEM include it?", LICENCE),
        ("Why is there no Standard or free edition?", "The AI Fabric needs a connection that SIEM Standard does not have. To try Kognis for free, start with Kognis Analyst Community. It works on its own and does not connect to other Kognis products."),
    ]),
    ("Your data", [
        ("Where does my data go?", "Your logs stay in your SIEM. If you choose a cloud AI model, rule descriptions and details of confirmed attacks go to it, with passwords and recognised personal data hidden first. With a local model, they stay on your network."),
    ]),
]

FORM = mailform("fabric-form", "Kognis AI Fabric demo", [
    NAME("fa"), MAIL("fa"), ORGN("fa"),
    field("fa-ask", "What would you ask it to catch?", "textarea", required=False, hint="One sentence, in your own words."),
], "Ask for a demo")

TITLE = "Kognis AI Fabric: Plain-English Threat Detection"
DESC = "Say what you want to catch. Kognis AI Fabric writes the detection rule, tests it on your own logs, waits for your approval and learns from every verdict."

MAIN = f"""  <main id="main">
{band("h1", "fabric", ("Ask for a demo", "#ask"), ("Compare editions", "ai-fabric-pricing.html"))}

    <section class="section section--alt" aria-labelledby="loop-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="loop-title">Rules used to wait for an expert. Now they start with a sentence.</h2>
          <p class="lede">Kognis SIEM, Kognis Analyst and Kognis Tune work as one loop, with a person at the point that matters.</p>
        </div>
        <ol class="pipeline pipeline--four">
{pipeline(STEPS)}
        </ol>
        <p class="pricing-note">{LICENCE}</p>
      </div>
    </section>

    <section class="section" aria-labelledby="why-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="why-title">Built to improve without going blind</h2>
        </div>
        <ul class="value__grid">
{values(WHY, IC)}
        </ul>
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="change-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="change-title">A different way to run security</h2>
        </div>
{table("Each item on the features page says whether it is built or planned.", ["", "The usual way", "With Kognis AI Fabric"], BEFORE_AFTER)}
      </div>
    </section>

    <section class="section" aria-labelledby="trust-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="trust-title">AI on your terms</h2>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in TRUST)}
        </dl>
      </div>
    </section>

{explore("Kognis AI Fabric", [
    ("ai-fabric-how-it-works.html", "How it works", "One command, from sentence to working rule."),
    ("ai-fabric-features.html", "Features", "What is built and what is planned."),
    ("ai-fabric-pricing.html", "Pricing", "Pro, Enterprise and MSSP, side by side."),
    ("ai-fabric-faq.html", "FAQ", "Control, licences and your data."),
])}

    <section class="section section--alt" aria-labelledby="ask-title">
      <div class="container split-ask">
        <div>
          <h2 class="section__title" id="ask-title">Your next defence starts with a sentence</h2>
          <p class="lede">{AVAILABILITY}</p>
        </div>
        <div id="ask">
{FORM}
        </div>
      </div>
    </section>
  </main>"""

LONG_STEPS = [
    ("Say it", "Type a sentence, such as &ldquo;Tell me when anyone is made an administrator on a server&rdquo;. You can also start from a noisy alert, or from an attack your team has confirmed."),
    ("See the rule", "Kognis Tune drafts a normal detection rule that your team can read and edit, and explains it in plain English."),
    ("See the proof", "The rule runs on your own past logs. You see how many alerts it would raise or remove. A change that would hide a confirmed attack is refused."),
    ("Approve", "A person decides. Nothing reaches Kognis SIEM without that approval."),
    ("Let it work", "Kognis SIEM checks events against the new rule, and Kognis Analyst investigates the alerts it raises."),
    ("Learn, or undo", "Verdicts on those alerts lead to the next proposal. Every change stays in the history, and you can roll it back."),
]
CTA = lambda title, second: cta(title, AVAILABILITY, BUTTON, second)

HOW_MAIN = f"""  <main id="main">
    <section class="page page--split container" aria-labelledby="page-title">
{page_head("How Kognis AI Fabric works", "From a sentence to a working defence", "You describe the threat and make the decision. The AI Fabric does the work in between.")}
      {PANEL}
    </section>

    <section class="section section--alt" aria-labelledby="steps-title">
      <div class="container">
        <h2 class="section__title" id="steps-title">The path of one command</h2>
        <ol class="ruled ruled--steps">
{chr(10).join(f"          <li><h3>{t}</h3><p>{d}</p></li>" for t, d in LONG_STEPS)}
        </ol>
      </div>
    </section>

{CTA("Try it with your own sentence", ("See all features", "ai-fabric-features.html"))}
  </main>"""

FEATURES_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis AI Fabric features", "What it does, and what comes next", "Each item says where it stands, so you can plan with no surprises.", '''
        <ul class="when-key"><li><span class="when when--now">Built</span> in the product code today</li><li><span class="when when--later">Planned</span> on the way, and may change</li></ul>''')}
      <h2 class="sr-only">Feature list</h2>
      <ul class="caps">
{features_html(CAPS, WHEN)}
      </ul>
    </section>

{CTA("Which one do you need first?", ("Compare editions", "ai-fabric-pricing.html"))}
  </main>"""

PRICING_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis AI Fabric pricing", "Three editions. The same safety in each.", "Testing, the known-attack lock, human approval and rollback are in every edition. " + LICENCE)}
      <h2 class="sr-only">Editions</h2>
      <ul class="plans plans--three">
{chr(10).join(PLANS)}
      </ul>
    </section>

    <section class="section section--alt" aria-labelledby="compare-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="compare-title">Pro, Enterprise and MSSP, side by side</h2>
        </div>
{table("What each edition covers may change before launch.", ["", "Pro", "Enterprise", "MSSP"], COMPARE)}
        <p class="pricing-note">See also <a href="siem-pricing.html">Kognis SIEM pricing</a>, <a href="pricing.html">Kognis Analyst pricing</a> and <a href="tune-pricing.html">Kognis Tune pricing</a>.</p>
      </div>
    </section>

{CTA("Find the edition that fits", ("Read the FAQ", "ai-fabric-faq.html"))}
  </main>"""

FAQ_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis AI Fabric FAQ", "Questions about the AI Fabric", "Who is in control, what you need and where your data goes.")}
{faq_groups(FAQ)}
    </section>

{CTA("Still have a question?", ("See how it works", "ai-fabric-how-it-works.html"))}
  </main>"""


def fabric_ld():
    return (f'{{"@type":"SoftwareApplication","@id":"{DOMAIN}/ai-fabric.html#software","name":"Kognis AI Fabric",'
            f'"applicationCategory":"SecurityApplication","applicationSubCategory":"AI detection engineering","url":"{DOMAIN}/ai-fabric.html",'
            f'"publisher":{{"@id":"{DOMAIN}/#org"}},"description":"{DESC}"}}')


# file, breadcrumb, title, description, social line, body. The first is the overview.
PAGES = [
    ("ai-fabric.html", "Kognis AI Fabric", TITLE, DESC, "Tell it once. Your whole defence learns.", MAIN),
    ("ai-fabric-how-it-works.html", "How it works", "How Kognis AI Fabric Works: From Sentence to Rule",
     "Follow one plain-English command through Kognis AI Fabric: it becomes a detection rule, is tested on past logs, approved by a person and then watched.",
     "From a sentence to a working defence.", HOW_MAIN),
    ("ai-fabric-features.html", "Features", "Kognis AI Fabric Features: Built Today and Planned",
     "Kognis AI Fabric features: plain-English detection rules, tests on your own logs, a lock on known attacks, one-click approval, rollback and private AI.",
     "What it does, and what comes next.", FEATURES_MAIN),
    ("ai-fabric-pricing.html", "Pricing", "Kognis AI Fabric Pricing: Pro, Enterprise and MSSP",
     "Compare Kognis AI Fabric Pro, Enterprise and MSSP. Licensed separately, for use with Kognis SIEM Pro and SIEM for providers.",
     "Three editions. The same safety in each.", PRICING_MAIN),
    ("ai-fabric-faq.html", "FAQ", "Kognis AI Fabric FAQ: Control, Licences and Data",
     "Answers about Kognis AI Fabric: whether it can change rules alone, which Kognis SIEM editions connect to it, and where your data goes.",
     "Who is in control, what you need and where your data goes.", FAQ_MAIN),
]
