"""Kognis Tune: tune.html and the loop that ties the three products together.
Used by build_site.py.

The launch date and price are not set yet. When they are, change STATUS (the
label on the home page card and the Tune page) and AVAILABILITY (the answer
to "When can I get it?") and run build_site.py."""
from siem_pages import ARROW, DOMAIN, IC, MAIL, NAME, ORGN, faq_html, faq_ld, field, mailform, svg, values

STATUS = "Launch date to be announced"
AVAILABILITY = "The launch date and pricing are not set yet. Leave your details and we will email you as soon as they are."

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
        <p class="loop__back">{svg(IC["back"])} The better rule goes back to the start, once a person approves it.</p>"""


HOW = [
    ("list", "It learns from triage",
     "Tune studies the false alarms and escalated incidents closed by Kognis Analyst. It pinpoints exactly which hosts, users or processes make the noise."),
    ("pen", "It writes and tunes rules",
     "It drafts targeted patches, exclusions and new detection rules in your SIEM's own syntax. Each comes with a plain-English explanation and its MITRE ATT&amp;CK mapping."),
    ("clock", "It proves the change first",
     "Every change is backtested against your historical logs, so you see the exact drop in alerts. It also flags rules that are broken or silently failing."),
    ("shield", "You approve, and you can undo",
     "Nothing reaches your SIEM until a person approves it, in one click. If you change your mind, roll it back instantly."),
]

FAQ = [
    ("What is detection engineering?", "It is the work of writing, testing and maintaining the rules that spot attacks. Good rules catch real threats without burying the team in false alarms. The work is never finished, because your systems and the attackers both keep changing."),
    ("Will tuning make us miss real attacks?", "That is the risk with any exclusion, which is why every change is tested on your past logs before you approve it. You see what the new rule would have caught and what it would have left out. If a change turns out to be wrong, you roll it back."),
    ("Can it change rules by itself?", "No. Tune proposes and a person approves. Nothing is deployed without that approval."),
    ("Which products does it work with?", "Kognis Tune works together with Kognis Analyst and Kognis SIEM. Analyst supplies the triage outcomes, and SIEM runs the improved rules."),
    ("What does it need to learn from?", "Closed alerts and historical logs. Tune learns from the outcomes in Kognis Analyst and tests changes against the logs in your SIEM."),
    ("When can I get it, and what does it cost?", AVAILABILITY),
]

FEATURES = [
    ("Noise report", "Shows which rules, hosts, users and processes cause the most false alarms."),
    ("Targeted exclusions", "Leaves out the one backup job or scanner that makes the noise, and nothing wider."),
    ("New detection rules", "Drafts rules from confirmed incidents, so a similar attack is caught sooner next time."),
    ("Rules in your SIEM's own language", "The output is a normal rule your team can read, edit and keep."),
    ("Rule health check", "Finds rules that are broken or have silently stopped working."),
    ("Backtests on your own logs", "Shows alerts before and after, and whether any real attack would have been missed."),
    ("Approval and rollback", "One click to approve, and one to undo."),
]

FORM = mailform("tune-form", "Kognis Tune enquiry", [
    NAME("tu"), MAIL("tu"), ORGN("tu"),
    field("tu-siem", "Which SIEM do you run?", required=False),
    field("tu-noise", "Which rule wastes the most of your time?", "textarea", required=False, hint="A sentence is enough."),
], "Keep me posted")

TITLE = "Kognis Tune: AI SIEM Rule Tuning, Detection Engineering"
DESC = "AI detection engineering that turns alert triage into better SIEM rules. Cut false positives, backtest every change and approve it in one click."

TUNE_MAIN = f"""  <main id="main">
    <section class="hero hero--siem container" aria-labelledby="tune-title">
      <div class="hero__content">
        <span class="eyebrow">Kognis Tune, AI detection engineering</span>
        <h1 class="hero__title" id="tune-title">Fix the rule, not just the alert.</h1>
        <p class="lede hero__lede">Kognis Tune turns the outcome of every triaged alert into sharper detection rules. The noise goes down, the real threats stay, and you approve every change.</p>
        <p class="tune__status">{STATUS}</p>
        <div class="hero__actions">
          <a class="btn btn--primary btn--lg" href="#ask">Hear about it first {ARROW}</a>
          <a class="btn btn--secondary btn--lg" href="#how">See how it works</a>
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
          <p class="lede">Most teams investigate alerts in one place and maintain rules in another, so the lessons rarely travel. Kognis Tune is built to work with Kognis Analyst and Kognis SIEM, and it connects the two halves.</p>
        </div>
{loop("tune.html")}
      </div>
    </section>

    <section class="section section--alt" id="features" aria-labelledby="features-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="features-title">What Kognis Tune will do</h2>
          <p class="lede">These features are planned for the first release.</p>
        </div>
        <dl class="ruled">
{chr(10).join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in FEATURES)}
        </dl>
      </div>
    </section>

    <section class="section" id="faq" aria-labelledby="faq-title">
      <div class="container">
        <h2 class="section__title" id="faq-title">Questions about Kognis Tune</h2>
        <div class="faq">
{faq_html(FAQ)}
        </div>
      </div>
    </section>

    <section class="section section--alt" id="pricing" aria-labelledby="tune-ask-title">
      <div class="container split-ask">
        <div>
          <h2 class="section__title" id="tune-ask-title">Pricing and launch date</h2>
          <p class="lede">{AVAILABILITY}</p>
          <p>You do not have to wait to cut the noise. <a href="soc-analyst.html">Kognis Analyst</a> triages false alarms today, and its verdicts are what Tune will learn from.</p>
          <p>To start by hand, read <a href="reduce-siem-false-positives.html">how to reduce SIEM false positives</a>.</p>
        </div>
        <div id="ask">
{FORM}
        </div>
      </div>
    </section>
  </main>"""


def tune_ld():
    return (f'{{"@type":"SoftwareApplication","@id":"{DOMAIN}/tune.html#software","name":"Kognis Tune",'
            f'"applicationCategory":"SecurityApplication","applicationSubCategory":"Detection engineering and SIEM rule tuning",'
            f'"url":"{DOMAIN}/tune.html","featureList":"{"; ".join(a for a, _ in FEATURES)}","publisher":{{"@id":"{DOMAIN}/#org"}},"description":"{DESC}"}}') + ",\n    " + faq_ld([("", FAQ)])
