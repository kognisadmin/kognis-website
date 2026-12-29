"""Guides: plain answers to what people search for before they know Kognis.
Used by build_site.py for guides.html and one page per guide.

Keep these useful to a reader who never buys anything. Say what a product
cannot do, link every outside number to its source, and update UPDATED when
a guide's text changes."""
import json

from siem_pages import ARROW, DATE

DOMAIN = "https://getkognis.com"
UPDATED = "2026-12-25"
UPDATED_TEXT = "December 25, 2026"
SOPHOS = "https://www.sophos.com/en-us/press/press-releases/sophos-active-adversary-report-2026-identity-attacks-dominate-as-threat-groups-proliferate"
SEMPERIS = "https://www.semperis.com/press-release/semperis-study-reveals-majority-ransomware-attacks-continue-during-holidays-weekends/"

# file, page title, description, heading, one-line summary for cards, body, (button, link)
GUIDES = [
    ("what-is-an-ai-soc-analyst.html",
     "What Is an AI SOC Analyst? A Plain Guide | Kognis",
     "What an AI SOC analyst does, what it should never do alone, how it differs from SOAR and a SIEM, and seven questions to ask before you trust one.",
     "What is an AI SOC analyst?",
     "What it does, what it cannot do, and how to test one before you trust it.",
     f"""
        <p class="lede">An AI SOC analyst is software that does the first work on a security alert. It reads the alert, gathers evidence from your tools, decides whether it looks real, and writes down why. A person then makes the decisions that carry risk.</p>

        <h2>What it does with one alert</h2>
        <p>Say your endpoint tool reports a strange script on a laptop in accounts. A human analyst would open four or five screens to understand it. An AI SOC analyst follows the same path:</p>
        <ol>
          <li><strong>Reads the alert</strong> and works out which person, computer and file it is about.</li>
          <li><strong>Looks around it.</strong> Did that person sign in from somewhere new? Has the script run on other machines?</li>
          <li><strong>Puts events in order,</strong> so you can see what happened first.</li>
          <li><strong>Gives a verdict</strong> with a confidence level, and the evidence behind it.</li>
          <li><strong>Suggests what to do next,</strong> such as isolating the laptop or closing the alert.</li>
        </ol>
        <p>The point is not that a machine is cleverer than your analyst. It is that it does these steps for every alert, including the ones that arrive at 3 am and the ones nobody has time to open.</p>

        <h2>How it differs from a SIEM and from SOAR</h2>
        <div class="table-wrap"><table class="compare compare--fit">
          <thead><tr><th scope="col">Tool</th><th scope="col">Its job</th><th scope="col">Where it stops</th></tr></thead>
          <tbody>
            <tr><th scope="row">SIEM</th><td>Collects logs and raises alerts when a rule matches</td><td>Somebody still has to investigate each alert</td></tr>
            <tr><th scope="row">SOAR</th><td>Runs playbooks you wrote in advance</td><td>Struggles when an alert does not fit a playbook</td></tr>
            <tr><th scope="row">AI SOC analyst</th><td>Investigates each alert and explains a verdict</td><td>Needs good alerts and logs to work from, and a person to own the decision</td></tr>
          </tbody>
        </table></div>

        <h2>What it cannot do</h2>
        <ul>
          <li><strong>See what you do not log.</strong> If nothing records sign-ins to an app, no AI can investigate them.</li>
          <li><strong>Be right every time.</strong> Language models make mistakes and can sound sure while making them. That is why the evidence matters more than the verdict.</li>
          <li><strong>Know your business.</strong> It cannot tell that the finance director is travelling unless something tells it.</li>
          <li><strong>Take responsibility.</strong> Shutting down a production server is a business decision.</li>
        </ul>

        <p>There is one more gap. Closing a false alarm does not fix the rule that raised it. Rule tuning is separate work, and it is what <a href="tune.html">Kognis Tune</a> is planned to do.</p>

        <h2>Seven questions to ask before you trust one</h2>
        <ol>
          <li>Can I see the evidence behind each verdict, or only a score?</li>
          <li>Can it run beside my team without acting, so I can compare its verdicts with ours?</li>
          <li>Which actions can it take, and can I require approval for each kind?</li>
          <li>Which AI model reads my alerts, and where does that data go?</li>
          <li>Is every action recorded in a log that nobody can quietly edit?</li>
          <li>What happens when the model is unavailable? Do alerts still reach a person?</li>
          <li>Can I try it on my own alerts before I pay?</li>
        </ol>
        <p>The second question is the most useful. Run the tool silently on real alerts for a few weeks and count how often it agrees with your analysts. Look hardest at the alerts it closed that they would have opened.</p>

        <h2>How Kognis does it</h2>
        <p><a href="soc-analyst.html">Kognis Analyst</a> works inside the SIEM and EDR you already run. The free Community edition triages alerts, explains each verdict and never acts on its own. Paid editions add full investigation and response with your approval. You bring your own AI model key, so you choose who reads your data. See <a href="how-it-works.html">how it works</a> or <a href="pricing.html">compare the editions</a>.</p>
""", ("Download Kognis Analyst free", "download.html")),

    ("what-is-an-ai-native-siem.html",
     "What Is an AI-Native SIEM? How to Choose One | Kognis",
     "What makes a SIEM AI native, how it differs from a traditional SIEM with an AI add-on, what a free SIEM really costs, and how to choose one.",
     "What is an AI-native SIEM?",
     "How it differs from an AI add-on, and what a free SIEM really costs.",
     f"""
        <p class="lede">An AI-native SIEM is a security log platform where AI investigation is part of the design. It still collects logs and runs detection rules. What changes is what happens after an alert: the system investigates it before a person opens the case.</p>

        <h2>First, what a SIEM does</h2>
        <p>SIEM stands for security information and event management. It gathers records from computers, servers, firewalls, cloud services and apps into one place, looks for signs of attack, and keeps the history for investigations and audits. Without one, the clues to a single attack sit in many systems that nobody reads together.</p>

        <h2>AI native or AI added on?</h2>
        <p>Almost every SIEM now mentions AI. These four checks tell you which kind you are looking at:</p>
        <div class="table-wrap"><table class="compare compare--fit">
          <thead><tr><th scope="col">Check</th><th scope="col">AI added on</th><th scope="col">AI native</th></tr></thead>
          <tbody>
            <tr><th scope="row">When AI starts</th><td>When you open a chat window and ask</td><td>As soon as an alert is raised</td></tr>
            <tr><th scope="row">What it can reach</th><td>The alert text</td><td>The same searches and history your analysts use</td></tr>
            <tr><th scope="row">What you get</th><td>A summary</td><td>A case with evidence, a timeline and a verdict to check</td></tr>
            <tr><th scope="row">What is recorded</th><td>The answer</td><td>Every step the AI took</td></tr>
          </tbody>
        </table></div>
        <p>One warning. Detection itself should not depend on a language model. Models are slow and costly for reading every log line, and their answers vary. Look for fixed rules that check every event, with AI doing the investigation afterwards.</p>

        <h2>What a free SIEM really costs</h2>
        <p>A free licence is only one part of the bill. Before you choose a free or open source SIEM, work out:</p>
        <ul>
          <li><strong>Storage.</strong> Logs grow fast. Measure a normal day before you pick a server.</li>
          <li><strong>Setup time.</strong> Ask how long it takes from download to the first useful alert.</li>
          <li><strong>Rules.</strong> Find out whether it comes with detection rules, and who keeps them up to date.</li>
          <li><strong>Attention.</strong> This is the largest cost. Somebody has to look at the alerts every day.</li>
          <li><strong>Limits.</strong> Check what happens at the edge of the free edition. Does it stop detecting, stop storing, or only warn you?</li>
          <li><strong>AI usage.</strong> If you bring your own model key, the model provider charges you for what you use.</li>
        </ul>

        <h2>Do you need a SIEM or an AI SOC analyst?</h2>
        <ul>
          <li><strong>You have a SIEM and too many alerts.</strong> Keep it and add an <a href="what-is-an-ai-soc-analyst.html">AI SOC analyst</a> on top.</li>
          <li><strong>You have no central logs.</strong> Start with a SIEM, because there is nothing to investigate without records.</li>
          <li><strong>You want to replace your SIEM.</strong> Run the new one beside the old one until its alerts match, then switch.</li>
        </ul>

        <h2>Where Kognis SIEM fits</h2>
        <p><a href="siem.html">Kognis SIEM</a> is in development and launches on {DATE} with a free Community edition, sized for trying it on a few of your own machines. Rules check every event, and AI agents investigate the alerts they raise. Licensed editions for larger organisations follow after launch.</p>
""", ("Join the Kognis SIEM launch list", "siem.html#launch")),

    ("weekend-ransomware-checklist.html",
     "Weekend Ransomware Checklist for Small Teams | Kognis",
     "Most ransomware is set off outside business hours. A practical checklist to run before a weekend or holiday, and what to do in the first hour of an attack.",
     "The weekend ransomware checklist",
     "What to check on Friday, and what to do in the first hour of an attack.",
     f"""
        <p class="lede">Attackers prefer the hours when nobody is looking. Work through this list before a weekend or a holiday. Most of it needs no new tools.</p>

        <h2>Why weekends</h2>
        <p>Sophos studied 661 incidents and found that <a href="{SOPHOS}" rel="noopener">88% of ransomware was deployed outside business hours</a>. Attackers needed only 3.4 hours to reach the server that controls every account. In a separate survey, Semperis found that <a href="{SEMPERIS}" rel="noopener">78% of companies cut security staffing by half or more</a> on holidays and weekends. The gap between those facts is what this list closes.</p>

        <h2>Before you leave on Friday</h2>
        <h3>People</h3>
        <ul>
          <li>Name one person who will be called, and one backup. Tell both of them.</li>
          <li>Write down who may decide to disconnect a server without asking anyone else.</li>
          <li>Keep phone numbers on paper or on a phone. If your network is locked, so is the contact list on it.</li>
        </ul>
        <h3>Accounts</h3>
        <ul>
          <li>Look at the list of administrators. Remove anyone who does not need to be there.</li>
          <li>Check that remote access and email both ask for a second factor, for every user.</li>
          <li>Turn off accounts of people who have left.</li>
        </ul>
        <h3>Systems</h3>
        <ul>
          <li>Install urgent updates on anything that faces the internet, starting with the VPN and firewall.</li>
          <li>Confirm that last night's backup finished, and that one copy cannot be reached with a normal admin account.</li>
          <li>Restore one file from that backup. A backup you have never restored is a hope, not a plan.</li>
        </ul>
        <h3>Alerts</h3>
        <ul>
          <li>Send a test alert. Does a phone ring, or does an email sit in an inbox until Monday?</li>
          <li>Choose the few alerts that should wake somebody: a new administrator, security software switched off, a sign-in from a country where you have no staff, and a very large upload.</li>
        </ul>

        <h2>If it happens: the first hour</h2>
        <ol>
          <li><strong>Disconnect affected machines from the network.</strong> Pull the cable or turn off Wi-Fi. Leave them switched on if you can, because evidence in memory is lost at shutdown.</li>
          <li><strong>Protect the backups.</strong> Disconnect them before you investigate anything else.</li>
          <li><strong>Call the person you named,</strong> and use phones. The attacker may be reading your email and chat.</li>
          <li><strong>Lock the accounts involved,</strong> administrators first.</li>
          <li><strong>Write down times and actions</strong> as you go. Insurers, regulators and investigators will ask.</li>
          <li><strong>Bring in help early.</strong> Contact your insurer, your incident response firm and your national cyber security agency. Some countries set short deadlines for reporting an attack.</li>
        </ol>
        <p>Do not wipe machines, and do not contact the attacker, until somebody with experience has looked.</p>

        <h2>Find out where you stand</h2>
        <p><a href="3am-test.html">The 3 am test</a> walks you through one Friday night in five questions and shows what time your organisation would notice. If the weak spot is that nobody looks at alerts overnight, that is the job <a href="soc-analyst.html">Kognis Analyst</a> was built for. A person still needs to be reachable for the decisions.</p>
""", ("Take the 3 am test", "3am-test.html")),
    ("self-hosted-ai-soc-analyst.html",
     "Self-Hosted AI SOC Analyst: What You Need | Kognis",
     "How to run an AI SOC analyst on your own server with your own LLM key: the three kinds of self-hosting, hardware, running costs and a one-week test.",
     "How to run a self-hosted AI SOC analyst",
     "Three kinds of self-hosting, what each one needs and how to test it in a week.",
     f"""
        <p class="lede">A self-hosted AI SOC analyst runs on your own computer or server instead of a vendor's cloud. Your alerts are stored on your side. Whether they also stay on your side depends on one more choice: which AI model reads them.</p>

        <h2>Self-hosted can mean three things</h2>
        <p>Vendors use the word loosely. Ask where the application runs, where the data is stored and where the model runs.</p>
        <div class="table-wrap"><table class="compare compare--fit">
          <thead><tr><th scope="col">Setup</th><th scope="col">What leaves your network</th><th scope="col">What you need</th></tr></thead>
          <tbody>
            <tr><th scope="row">Vendor's cloud</th><td>Alerts, evidence and results</td><td>An account</td></tr>
            <tr><th scope="row">Your server, hosted model</th><td>The text sent to the AI model</td><td>A small server and a model API key</td></tr>
            <tr><th scope="row">Your server, local model</th><td>Nothing</td><td>A server with a graphics card, and time to run it</td></tr>
          </tbody>
        </table></div>
        <p>The middle option suits most teams. It keeps the records at home and costs little to start. The third is for sites where no text may leave, such as closed government or factory networks.</p>

        <h2>Why bring your own AI key</h2>
        <ul>
          <li><strong>You choose who reads your alerts.</strong> The contract and the data rules are between you and the model provider.</li>
          <li><strong>You see the real cost.</strong> The provider bills you for use, with no markup hidden in a licence.</li>
          <li><strong>You can stop it.</strong> Revoke the key and the text stops flowing at once.</li>
        </ul>
        <p>Check two settings at the provider before you start: whether your text is used for training, and how long it is kept.</p>

        <h2>What it costs to run</h2>
        <p>There are four parts: the licence, the server, the AI usage and your time. AI usage is the one people forget. To estimate it, multiply your alerts per day by the average text sent for each alert, then by your provider's price. Measure one normal day first, because a single noisy rule can double the bill. Fixing <a href="reduce-siem-false-positives.html">the rules that raise false alarms</a> lowers it for good.</p>

        <h2>Security checks before you install</h2>
        <ol>
          <li>Give the tool its own account in your SIEM and EDR, with read access only.</li>
          <li>Check whether its web page is open to the whole network or only to the machine it runs on.</li>
          <li>Find out how it stores your passwords and API keys. They should be encrypted.</li>
          <li>Ask what it does with instructions hidden inside an alert. Attackers can write text into logs.</li>
          <li>Confirm that it cannot take action until you allow it.</li>
          <li>For an open source project, look at when it was last updated and who answers security reports.</li>
        </ol>

        <h2>A one-week test</h2>
        <ol>
          <li><strong>Day 1.</strong> Install it, connect one SIEM and one endpoint tool, and leave it in recommend-only mode.</li>
          <li><strong>Days 2 to 4.</strong> Work as usual. Do not look at its verdicts yet, so they cannot influence you.</li>
          <li><strong>Day 5.</strong> Compare. Count the alerts where you agree and read every one where you do not.</li>
          <li><strong>Then decide.</strong> The dangerous mistakes are real threats it called harmless. One of those matters more than fifty false alarms it passed on.</li>
        </ol>

        <h2>How Kognis does it</h2>
        <p><a href="soc-analyst.html">Kognis Analyst</a> Community is the middle option, free. It runs with Docker on a Mac, Windows or Linux machine with 8 GB of memory, listens only on that machine, and uses the AI model key you add. It only recommends. The Enterprise edition covers the third option, with a self-hosted model and no outside connection. <a href="security.html#data">See where the data goes in each edition</a>.</p>
""", ("Download Kognis Analyst free", "download.html")),

    ("reduce-siem-false-positives.html",
     "How to Reduce SIEM False Positives: 7 Steps | Kognis",
     "A step-by-step way to cut SIEM false positives without missing attacks: find the noisy rules, write narrow exclusions, test on past logs and review them.",
     "How to reduce SIEM false positives",
     "Seven steps to quieter rules, with a worked Sigma example.",
     """
        <p class="lede">Most false alarms come from a handful of rules. Find those, learn why they fire, make the smallest change that fixes them and test it on past logs before it goes live. Closing alerts faster only hides the problem.</p>

        <h2>1. Measure before you change anything</h2>
        <p>Export the alerts of the last 30 days. For each rule, count the alerts and how many turned out to be real. If closed alerts carry no reason, start recording one today. Three labels are enough: real threat, false alarm, and true but harmless.</p>

        <h2>2. Start with the loudest rules</h2>
        <p>Sort by number of false alarms and take the top five. Do not start with the rule that annoys you most. Annoying and loud are often different rules.</p>

        <h2>3. Find out why each one fires</h2>
        <div class="table-wrap"><table class="compare compare--fit">
          <thead><tr><th scope="col">Cause</th><th scope="col">Example</th><th scope="col">Fix</th></tr></thead>
          <tbody>
            <tr><th scope="row">Something you run on purpose</th><td>A backup job or vulnerability scanner</td><td>Exclude that account and that address together</td></tr>
            <tr><th scope="row">Threshold too low</th><td>Three failed sign-ins on a Monday morning</td><td>Raise the count, or require a success afterwards</td></tr>
            <tr><th scope="row">Missing context</th><td>An administrator doing administrator work</td><td>Add the user's role or the server's purpose</td></tr>
            <tr><th scope="row">A broken source</th><td>A field changed name after an update</td><td>Repair the log source, not the rule</td></tr>
            <tr><th scope="row">A rule nobody needs</th><td>It detects an attack on software you do not own</td><td>Switch it off and write down why</td></tr>
          </tbody>
        </table></div>

        <h2>4. Make the smallest exclusion that works</h2>
        <p>Suppose a rule for failed Windows sign-ins fires every night because a backup job uses an old password. The tempting fix is to ignore the account. The safe fix is to ignore that account only from the backup server:</p>
        <pre class="codeblock" tabindex="0"><code>detection:
  selection:
    EventID: 4625
  filter_backup:
    TargetUserName: svc-backup
    IpAddress: 10.20.4.11
  condition: selection and not filter_backup</code></pre>
        <p>If an attacker steals that account and uses it elsewhere, the rule still fires. This example uses <a href="https://sigmahq.io/" rel="noopener">Sigma</a>, an open format for detection rules. And do fix the old password.</p>

        <h2>5. Test the change on past logs</h2>
        <p>Run the old rule and the new rule over the same 30 days. You want two numbers: how many alerts disappear, and how many <strong>real</strong> ones disappear with them. The second must be zero. If you have no real attack in that period, run a harmless simulation of one and check that the new rule sees it.</p>

        <h2>6. Record who approved it, and when it ends</h2>
        <p>Every exclusion is a small blind spot. Write down the reason, the owner and a date to look at it again. Keep rules in version control if you can, so any change can be undone in a minute.</p>

        <h2>7. Repeat every month</h2>
        <p>Networks change, so the loudest rule in March will not be the loudest in June. One hour a month on the top five does more than one large clean-up each year. Look for silent rules too. A rule that has never fired may be broken.</p>

        <h2>Mistakes that hide real attacks</h2>
        <ul>
          <li>Excluding a whole server, a whole network or every administrator.</li>
          <li>Excluding by process name alone. Attackers rename their tools.</li>
          <li>Switching a rule off for the weekend and forgetting it.</li>
          <li>Lowering the severity until nobody reads it.</li>
        </ul>

        <h2>Where AI helps, and where it does not</h2>
        <p>AI is good at the slow parts: reading hundreds of closed alerts, spotting what they share and drafting the exclusion. It should not approve its own change. Ask any tool to show the test results and leave the last click to a person.</p>
        <p><a href="soc-analyst.html">Kognis Analyst</a> triages alerts and labels each one today, which gives you step 1. <a href="tune.html">Kognis Tune</a> is coming soon to handle steps 2 to 6: it drafts the change, tests it on your past alerts or logs and waits for your approval.</p>
""", ("See how Kognis Tune works", "tune-how-it-works.html")),
]

_cards = "\n".join(f"""          <li class="card product">
            <h3 class="product__name"><a href="{f}">{h}</a></h3>
            <p>{s}</p>
          </li>""" for f, _, _, h, s, _, _ in GUIDES)

CARDS = f"""        <ul class="products__grid guides">
{_cards}
        </ul>"""

_list = "\n".join(f'          <li><a href="{f}"><strong>{h}</strong> <span>{s}</span></a></li>' for f, _, _, h, s, _, _ in GUIDES)
HOME_GUIDES = f"""    <section class="section section--alt" aria-labelledby="guides-title">
      <div class="container guidelist">
        <div>
          <h2 class="section__title" id="guides-title">Learn before you buy</h2>
          <p class="lede">Plain guides, useful whichever product you choose.</p>
        </div>
        <ul class="explore explore--list">
{_list}
        </ul>
      </div>
    </section>
"""

HUB_TITLE = "Cyber Security Guides: AI SOC, SIEM, Ransomware | Kognis"
HUB_DESC = "Plain guides from Kognis: AI SOC analysts and how to host one yourself, choosing an AI-native SIEM, fewer false positives and a ransomware checklist."
HUB_MAIN = f"""  <main id="main">
    <section class="page container" aria-labelledby="hub-title">
      <div class="page__head">
        <h1 id="hub-title">Cyber security guides</h1>
        <p class="lede">Plain answers to the questions people ask before they choose a security product.</p>
      </div>
{CARDS.replace("<h3", "<h2").replace("</h3>", "</h2>")}
    </section>
  </main>"""


def guide_main(f, h, body, cta):
    at = [g[0] for g in GUIDES].index(f)
    more = " and ".join(f'<a href="{g[0]}">{g[3]}</a>' for g in (GUIDES * 2)[at + 1:at + 3])
    return f"""  <main id="main">
    <article class="page container">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="guides.html">Guides</a></nav>
      <h1>{h}</h1>
      <p class="guide__date">By Kognis. Updated <time datetime="{UPDATED}">{UPDATED_TEXT}</time>.</p>
      <div class="prose guide">{body}      </div>
      <p class="guide__cta"><a class="btn btn--primary btn--lg" href="{cta[1]}">{cta[0]} {ARROW}</a></p>
      <p>Read next: {more}</p>
    </article>
  </main>"""


def guide_ld(f, h, desc):
    return json.dumps({
        "@type": "Article", "headline": h, "description": desc, "url": f"{DOMAIN}/{f}",
        "mainEntityOfPage": f"{DOMAIN}/{f}", "image": f"{DOMAIN}/assets/img/og-brand.png",
        "datePublished": UPDATED, "dateModified": UPDATED, "inLanguage": "en",
        "author": {"@id": f"{DOMAIN}/#org"}, "publisher": {"@id": f"{DOMAIN}/#org"}}, separators=(",", ":"))
