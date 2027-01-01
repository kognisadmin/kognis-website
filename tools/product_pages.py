"""Kognis Analyst features and FAQ, and the security page. Used by
build_site.py. Every statement here must be true of the shipped product;
sources are the kognis-docs architecture and implementation guides and the
edition table in build_site.py. Do not add certifications, customers or
figures that nobody has confirmed."""
from siem_pages import ARROW, DATE, EMAIL, cta, explore, faq_groups, features_html, page_head, table

# ------------------------------------------------ Kognis Analyst ----
QUEUE = [
    ("Failed sign-ins, svc-backup", "Microsoft Sentinel", "False alarm", "97%", "ok"),
    ("Office started PowerShell, HR-LT-12", "CrowdStrike Falcon", "Real threat", "94%", "bad"),
    ("New administrator, j.osei", "Splunk", "Needs a person", "58%", "ask"),
    ("Port scan, scanner-02", "Elastic Security", "Harmless", "99%", "ok"),
]
QUEUE_PANEL = f"""<figure class="casefile queue" data-hero-anim>
          <div class="casefile__bar"><span>Alert queue</span><span>4 of 4 triaged</span></div>
          <table>
            <thead><tr><th scope="col">Alert</th><th scope="col">Verdict</th><th scope="col">Confidence</th></tr></thead>
            <tbody>
{chr(10).join(f'              <tr><th scope="row">{a} <span>{s}</span></th><td><span class="verdict verdict--{k}">{v}</span></td><td>{c}</td></tr>' for a, s, v, c, k in QUEUE)}
            </tbody>
          </table>
          <div class="casefile__verdict"><p><strong>Why HR-LT-12 is a real threat.</strong> A document opened from email started PowerShell, which then contacted a server this company has never used. <strong>Recommended: isolate the laptop.</strong></p></div>
          <figcaption>Illustrative example of Kognis Analyst triage.</figcaption>
        </figure>"""

SIEMS = ["Splunk Enterprise Security", "Microsoft Sentinel", "Google SecOps", "Elastic Security", "IBM QRadar"]
EDRS = ["CrowdStrike Falcon", "Microsoft Defender for Endpoint", "SentinelOne", "Palo Alto Cortex XDR", "Trend Vision One", "Sophos Intercept X"]


def tools_list():
    col = lambda t, xs: f"""          <div>
            <h3>{t}</h3>
            <ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul>
          </div>"""
    return f"""        <div class="toolset">
{col("SIEM", SIEMS)}
{col("Endpoint security (EDR and XDR)", EDRS)}
        </div>
        <p class="proof__caption">Product names belong to their owners. Listing them here means Kognis Analyst can connect to them, not that their owners endorse it.</p>"""


A_WHEN = {"now": "All editions", "pro": "Pro and up", "later": "Enterprise"}
A_CAPS = [
    ("Connect", "plug", [
        ("now", "One SIEM and one EDR, from the list below"), ("now", "One shared event model, built on OCSF"),
        ("pro", "Five connectors included, more at $100 a month each"), ("later", "Unlimited connectors")]),
    ("Triage", "eye", [
        ("now", "A verdict on every alert"), ("now", "A confidence score and a written reason"),
        ("now", "Shadow mode, to compare its verdicts with yours"), ("pro", "About 5,000 alerts a day"), ("later", "Alert volume by contract")]),
    ("Investigate", "search", [
        ("pro", "Related events pulled into one case"), ("pro", "Users, hosts, addresses and files put in context"),
        ("pro", "A timeline of what happened")]),
    ("Respond", "term", [
        ("now", "Recommended next steps"), ("pro", "Containment after a person approves"),
        ("pro", "Case updates written back to your SIEM or EDR"), ("later", "Automatic action, with limits per type of action")]),
    ("Govern", "shield", [
        ("now", "Tamper-evident audit trail"), ("now", "Separate analyst and manager roles"),
        ("pro", "Single sign-on and audit export"), ("later", "SCIM and custom roles"), ("later", "Audit retention controls")]),
    ("Report and deploy", "stack", [
        ("now", "Runs on your own machine with Docker"), ("now", "Your own AI model key"),
        ("pro", "Monthly value reports"), ("pro", "Hosted by Kognis, if you prefer"), ("later", "Your private cloud, or fully air-gapped")]),
]

CONTROLS = [
    ("How far it may go", "Choose between recommending, acting after approval, and acting alone. Your edition sets the upper limit, and you can always choose less."),
    ("How sure it must be", "Set the confidence an alert needs before Kognis may close it. Anything below that goes to a person."),
    ("What it must never close", "List your most important servers. A real threat to one of them always reaches a person."),
    ("What is already known", "Register false alarms your team has confirmed, so the same noise is dealt with the same way each time."),
]

A_FEATURES_MAIN = f"""  <main id="main">
    <section class="page page--split container" aria-labelledby="page-title">
{page_head("Kognis Analyst features", "Everything a first&#8209;line analyst does, for every alert", "Kognis Analyst connects to the tools you own, triages each alert, explains its verdict and helps you respond. Each feature shows the edition it starts in.", '''
        <ul class="when-key">
          <li><span class="when when--now">All editions</span> including the free Community edition</li>
          <li><span class="when when--pro">Pro and up</span> from $750 a month</li>
          <li><span class="when when--later">Enterprise</span> from $1,650 a month</li>
        </ul>''')}
      {QUEUE_PANEL}
    </section>

    <section class="section section--alt" aria-labelledby="caps-title">
      <div class="container">
        <h2 class="sr-only" id="caps-title">Feature list</h2>
        <ul class="caps">
{features_html(A_CAPS, A_WHEN)}
        </ul>
        <p class="pricing-note">The MSSP edition has everything in Enterprise, for many separate clients. <a href="pricing.html">Compare all editions</a>.</p>
      </div>
    </section>

    <section class="section" id="integrations" aria-labelledby="tools-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="tools-title">Connects to the tools you already own</h2>
          <p class="lede">You keep your SIEM and your endpoint tools. If one of them sits on a closed network, a small connector agent runs beside it and sends the alerts out.</p>
        </div>
{tools_list()}
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="controls-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="controls-title">You set the limits</h2>
          <p class="lede">An AI analyst is only useful if you can tell it where to stop.</p>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in CONTROLS)}
        </dl>
      </div>
    </section>

{cta("Test it on your own alerts", "The Community edition is free and only recommends, so nothing in your network changes.", ("Download free", "download.html"), ("Compare editions", "pricing.html"), "No sign-up, no credit card.")}
  </main>"""

A_FAQ = [
    ("The basics", [
        ("What is Kognis Analyst?", 'Kognis Analyst is an AI SOC analyst. It reads the alerts from your security tools, works out which ones matter, explains why and recommends what to do. Read <a href="what-is-an-ai-soc-analyst.html">what an AI SOC analyst is</a> for the wider picture.'),
        ("Does it replace my SIEM or EDR?", 'No. It works with the ones you already run. It reads their alerts, looks up the evidence and writes its verdict. If you have no SIEM yet, look at <a href="siem.html">Kognis SIEM</a>.'),
        ("Which tools does it connect to?", f"SIEM: {', '.join(SIEMS[:-1])} and {SIEMS[-1]}. Endpoint security: {', '.join(EDRS[:-1])} and {EDRS[-1]}. Community connects one of each, and paid editions connect more."),
        ("Does the Community edition connect to other Kognis products?", "No. It works on its own with the SIEM and endpoint security you already run. It does not connect to Kognis SIEM, Kognis Tune or the AI Fabric."),
        ("Will it replace my analysts?", "It takes over the first look at each alert. Your analysts still make the decisions that carry risk, handle the unclear cases and know your business in ways it cannot."),
    ]),
    ("Trust and control", [
        ("How do I know its verdicts are right?", "Every verdict shows its reasoning and a confidence score. Start in shadow mode, where it investigates without acting, and compare its verdicts with your analysts' before you rely on it."),
        ("Will it act on its own?", "Community only recommends. Pro acts after a person approves. Enterprise can act on its own within limits you set for each kind of action."),
        ("Can I make sure some servers always reach a person?", "Yes. You list your most important hosts, and a real threat to one of them is always sent to a person."),
        ("Can an attacker trick it through the text of an alert?", 'Any AI that reads outside text faces this risk. Kognis Analyst treats alert content as data and never runs it as a command, your limits on its actions still apply, and every action is recorded. See <a href="security.html">security and trust</a>.'),
        ("What happens to rules that keep raising false alarms?", 'Its verdicts show which rules make the noise. <a href="tune.html">Kognis Tune</a> can use the verdicts of a paid edition to propose better rules for your approval. The Community editions do not connect to each other.'),
    ]),
    ("Running it", [
        ("What do I need to run it?", "A Mac, a Windows 10 or 11 PC, or a Linux machine, with Docker, 8 GB of memory and 10 GB of free disk space. You also need an API key from an AI model provider."),
        ("Where does my alert data go?", "Community runs on your own computer or server. Alerts go only to the AI model provider whose key you add. Enterprise can run with a self-hosted model, so nothing leaves your network."),
        ("My SIEM is on a closed network. Can it still connect?", "Yes. A connector agent runs inside that network and sends the alerts to Kognis, so you do not have to open the SIEM to the outside."),
        ("Is Kognis Analyst open source?", 'The installer files on <a href="https://github.com/kognisadmin/kognis-community" rel="noopener">GitHub</a> are open source under Apache 2.0. Kognis Analyst itself has its own licence. The Community edition is free to use.'),
        ("What does it cost?", 'Community is free. Pro is $750 a month, Enterprise is $1,650 a month, and MSSP is $250 per client a month with a $1,500 minimum. There are no per-seat fees. See <a href="pricing.html">pricing</a>, which also answers licence questions.'),
        ("How do I start?", 'Download Community, connect one SIEM and one EDR, and let it run in shadow mode. <a href="get-started.html">Get started</a> explains the three stages.'),
    ]),
]

A_FAQ_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Kognis Analyst FAQ", "Questions about Kognis Analyst", f'What it does, how far you can trust it and what it needs. If your question is not here, <a href="contact.html">ask us</a>.')}
{faq_groups(A_FAQ)}
    </section>

{cta("Still deciding?", "The quickest answer is your own alert queue. Install Community and compare its verdicts with yours.", ("Download free", "download.html"), ("See how it works", "how-it-works.html"))}
  </main>"""

A_EXPLORE = explore("Kognis Analyst", [
    ("how-it-works.html", "How it works", "From connecting your tools to a verdict you can check."),
    ("analyst-features.html", "Features", "Every feature, and the edition it starts in."),
    ("pricing.html", "Pricing", "Free Community edition. Pro from $750 a month."),
    ("analyst-faq.html", "FAQ", "Trust, data, setup and cost."),
])

A_TOOLS = f"""    <!-- ==== Tools and links ==== -->
    <section class="section section--alt" aria-labelledby="tools-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="tools-title">Works with the tools you already own</h2>
          <p class="lede">Keep your SIEM and your endpoint security. Kognis Analyst connects to both.</p>
        </div>
{tools_list()}
      </div>
    </section>

{A_EXPLORE}
    <!-- ==== /Tools and links ==== -->

"""

# ------------------------------------------------------ security ----
PRINCIPLES = [
    ("Your data stays where you put it", "Kognis Analyst and Kognis SIEM can run on your own machine or server. Logs and cases are stored there. You choose which AI model reads them."),
    ("AI has limits it cannot change", "Fixed rules outside the model decide what it may do. In Kognis Analyst the limit starts at recommending. You raise it, and only as far as you want."),
    ("Outside text is never an instruction", "Attackers can write into logs and alerts. Kognis handles that text as data to examine and never runs it as a command."),
    ("People own the risky decisions", "Where approval is required, nothing happens without it. Kognis Tune will not change a rule until a person says yes."),
    ("Every action leaves a record", "Actions by people and by AI go into an audit log. In Kognis Analyst each entry is chained to the one before it, so a quiet edit shows."),
    ("Access follows the role", "Analysts and managers see different controls, enforced on the server. When you disable a user, their open sessions end too."),
]

FLOWS = [
    ("Kognis Analyst Community", "Your own computer or server", "The AI provider whose key you add"),
    ("Kognis Analyst Pro", "Your own server, or Kognis cloud", "Your AI provider, or a model hosted by Kognis"),
    ("Kognis Analyst Enterprise", "Your server, your private cloud, Kognis cloud, or fully air-gapped", "Your AI provider, a model hosted by Kognis, or your own local model"),
    ("Kognis SIEM Standard", "Your own Linux server", "The AI provider whose account you add. Secrets and personal data can be masked first"),
    ("Kognis SIEM Pro, planned", "Your own servers", "Your AI provider, a model in your own cloud, or a local one"),
    ("Kognis Tune, coming soon", "Your own computer or server", "None, a Claude account that you add, or a local model"),
]

DETAILS = [
    ("Passwords and keys", "Connector passwords and API keys are encrypted when stored and are never shown again after you save them."),
    ("Keeping clients apart", "In editions that serve many clients, each request is tied to one client on the server. A request for another client's data is refused before it is handled."),
    ("Local by default", "Kognis Analyst Community listens only on your own computer. Nobody else on the network can open it unless you change that."),
    ("Sensitive text in logs", "Text that looks like a password or key is removed from Kognis Analyst's own logs."),
    ("This website", 'It sets no cookies and has no sign-up. <a href="privacy.html">Read the privacy page</a>.'),
]

SECURITY_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="page-title">
{page_head("Security and trust", "Security you can check, not just believe", "You are giving a security product access to your most sensitive records. This page explains where that data goes, what the AI may do with it and who stays in charge.")}
      <h2 class="sr-only">How we design our products</h2>
      <dl class="ruled">
{chr(10).join(f"        <div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in PRINCIPLES)}
      </dl>
    </section>

    <section class="section section--alt" id="data" aria-labelledby="data-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="data-title">Where your data goes</h2>
          <p class="lede">Two questions matter: where is it stored, and which AI model reads it?</p>
        </div>
{table(f"Kognis SIEM Standard launches {DATE}. Kognis Tune is coming soon.", ["Product", "Stored on", "AI model that reads it"], FLOWS)}
      </div>
    </section>

    <section class="section" aria-labelledby="details-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="details-title">The details reviewers ask for</h2>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in DETAILS)}
        </dl>
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="review-title">
      <div class="container split-ask">
        <div>
          <h2 class="section__title" id="review-title">Reviewing Kognis for your organisation?</h2>
          <p class="lede">Send us your security questionnaire, or ask about architecture, deployment or compliance. A person replies.</p>
          <a class="btn btn--primary btn--lg" href="mailto:{EMAIL}?subject=Security%20review">Email your questions {ARROW}</a>
        </div>
        <div id="report">
          <h2 class="section__title">Found a security problem?</h2>
          <p class="lede">Please tell us before you tell anyone else, so we can fix it first. Say what you found and how to repeat it.</p>
          <a class="btn btn--secondary btn--lg" href="mailto:{EMAIL}?subject=Security%20report">Report it to us</a>
        </div>
      </div>
    </section>
  </main>"""
