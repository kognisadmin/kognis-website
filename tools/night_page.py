"""The 3 am test: an interactive break-in story that ends in an enquiry.
night.js runs it. Used by build_site.py for 3am-test.html and the home page
band.

The night is an illustration and the page says so. The numbers beside it are
real, and each one links to its source. Check them before changing them."""
import html as _html

from siem_pages import ARROW, DATE, MAIL, NAME, field, mailform

PAGE = "3am-test.html"
SOPHOS = "https://www.sophos.com/en-us/press/press-releases/sophos-active-adversary-report-2026-identity-attacks-dominate-as-threat-groups-proliferate"
SEMPERIS = "https://www.semperis.com/press-release/semperis-study-reveals-majority-ransomware-attacks-continue-during-holidays-weekends/"

# minutes since the break-in, day, clock, what happens, question, gap shown in the result
STEPS = [
    (0, "Friday", "11:52 pm", "A stolen password works.",
     "Someone signs in as one of your colleagues, from a country where you have no staff.",
     "Would anyone in your organisation be told tonight?", "Spotting a strange sign-in at night"),
    (48, "Saturday", "12:40 am", "They make themselves an administrator.",
     "A new admin account appears. It has a dull name, so it looks like it belongs there.",
     "Would somebody question that account before morning?", "Questioning a new admin account"),
    (204, "Saturday", "3:16 am", "They reach the server that controls every account.",
     "In the real break-ins Sophos studied, getting this far took just 3.4 hours.",
     "If an alert fired at 3 am, would anyone look at it?", "Looking at an alert at 3 am"),
    (278, "Saturday", "4:30 am", "Your files start to leave.",
     "Contracts, payroll and customer records are copied out, a few at a time.",
     "Would you notice that much data leaving overnight?", "Noticing data leaving overnight"),
    (353, "Saturday", "5:45 am", "The first computer locks.",
     "Ransomware starts on one machine and looks for the next.",
     "Could somebody cut that machine off before it spreads?", "Cutting off a machine at the weekend"),
]
END = (3398, "Monday", "8:30 am")  # staff come back: Friday 11:52 pm + 56 h 38 min

SCENE = '<div class="night__scene" data-night-scene aria-hidden="true"></div>'


def _steps():
    out = []
    for i, (mins, day, clock, title, text, ask, gap) in enumerate(STEPS):
        out.append(f"""          <li class="night__step" data-step data-mins="{mins}" data-day="{day}" data-clock="{clock}" data-gap="{_html.escape(gap)}">
            <p class="night__when">{day}, {clock}</p>
            <h2 class="night__event" tabindex="-1">{title}</h2>
            <p class="night__text">{text}</p>
            <p class="night__ask" id="ask-{i}">{ask}</p>
            <div class="night__answers" role="group" aria-labelledby="ask-{i}" hidden>
              <button type="button" class="btn btn--secondary btn--lg" data-answer="yes">Yes</button>
              <button type="button" class="btn btn--secondary btn--lg" data-answer="no">No</button>
              <button type="button" class="btn btn--secondary btn--lg" data-answer="unsure">Not sure</button>
            </div>
          </li>""")
    return "\n".join(out)


FORM = mailform("night-form", "My 3 am test", [
    NAME("nt"), MAIL("nt"),
    field("nt-message", "Your message", "textarea", error="Please tell us a little about your organisation.",
          hint="Change or remove anything you would rather not share."),
], "Ask Kognis about my night")

FACTS = [
    ("88%", "of ransomware is set off outside business hours.", SOPHOS, "Sophos, 661 incidents, 2026"),
    ("3.4 hours", "is how fast attackers reached the server that controls every account.", SOPHOS, "Sophos, 661 incidents, 2026"),
    ("78%", "of companies cut security staffing by half or more on holidays and weekends.", SEMPERIS, "Semperis survey, 2025"),
]
facts_html = "\n".join(f'          <div><dt>{n}</dt><dd>{t} <a href="{u}" rel="noopener">{s}</a></dd></div>' for n, t, u, s in FACTS)

NIGHT_MAIN = f"""  <main id="main">
    <section class="night" data-night aria-labelledby="night-title">
      <!-- Runs before first paint, so the list never flashes up and jumps. -->
      <script>document.currentScript.parentNode.classList.add("is-live");</script>
      <div class="container night__layout">
        <div class="night__panel">
          <p class="night__clock" data-night-clock aria-hidden="true"><span data-day>{STEPS[0][1]}</span> <strong data-time>{STEPS[0][2]}</strong></p>
          <div data-night-intro>
            <h1 class="night__title" id="night-title">What time would you find out?</h1>
            <p class="lede">It is Friday night and everyone has gone home. Somebody has just stolen a password. Answer five questions to see when your organisation would notice.</p>
            <button type="button" class="btn btn--primary btn--lg" data-night-start>Start the night {ARROW}</button>
            <p class="night__small">Takes about a minute. Your answers stay in your browser.</p>
          </div>
          <ol class="night__steps">
{_steps()}
          </ol>
          <button type="button" class="night__back" data-night-back hidden>Back</button>
          <div class="night__result" data-night-result hidden>
            <h2 class="night__event" tabindex="-1" data-result-title></h2>
            <p class="night__text" data-result-text></p>
            <div data-result-gaps>
              <p class="night__ask">What you could not say yes to</p>
              <ul class="night__gaps"></ul>
            </div>
            <div class="night__answers">
              <a class="btn btn--primary btn--lg" href="#ask">Ask Kognis about my night {ARROW}</a>
              <button type="button" class="btn btn--secondary btn--lg" data-night-share>Challenge a colleague</button>
            </div>
            <p class="night__small" role="status" data-share-status></p>
            <button type="button" class="night__back" data-night-again>Start again</button>
          </div>
        </div>
        {SCENE}
      </div>
    </section>

    <section class="section" id="ask" aria-labelledby="ask-title">
      <div class="container split-ask">
        <div>
          <h2 class="section__title" id="ask-title">Let's change how your night ends</h2>
          <p class="lede">Tell us what you use today. A person from Kognis will reply with how our products would handle this night in your organisation.</p>
          <p>Kognis Analyst triages and investigates the alerts your security tools raise, day and night. It is <a href="soc-analyst.html">available now</a>, with a free edition.</p>
          <p>Kognis SIEM collects your logs and detects attacks as they happen. It <a href="siem.html">launches {DATE}</a>.</p>
        </div>
{FORM}
      </div>
    </section>

    <section class="section section--alt" aria-labelledby="facts-title">
      <div class="container">
        <div class="section__head">
          <h2 class="section__title" id="facts-title">Why we set it on a Friday night</h2>
          <p class="lede">The night above is an illustration. The pattern behind it is real. Use our <a href="weekend-ransomware-checklist.html">weekend ransomware checklist</a> to close the gaps.</p>
        </div>
        <dl class="facts">
{facts_html}
        </dl>
      </div>
    </section>
  </main>"""

HOME_BAND = f"""    <section class="night night--band" data-night-loop aria-labelledby="band-title">
      <div class="container night__layout">
        <div class="night__panel">
          <p class="night__clock" data-night-clock aria-hidden="true"><span data-day>Saturday</span> <strong data-time>3:16 am</strong></p>
          <h2 class="night__title" id="band-title">What time would you find out?</h2>
          <p class="lede">Attackers wait until you go home. <a href="{SOPHOS}" rel="noopener">Sophos found</a> that 88% of ransomware is set off outside business hours. See how one night would go in your organisation.</p>
          <a class="btn btn--primary btn--lg" href="{PAGE}">Take the 3 am test {ARROW}</a>
          <p class="night__small">Five questions, about a minute.</p>
        </div>
        {SCENE}
      </div>
    </section>
"""
