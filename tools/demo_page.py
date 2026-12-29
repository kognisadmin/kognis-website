"""demo.html: sign up for a product demo, then see it on the page.

The page holds no demo content. It talks to the kognis-demo Worker (folder kognis-demo-access,
outside this public repository), which checks the captcha and the emailed code and only then hands out
the demo. While ON is False nothing about demos appears on the website."""
import json
import pathlib

API = "https://kognis-demo.getkognis.workers.dev"
TURNSTILE_SITE_KEY = "0x4AAAAAAHG3e79ezOsP1pC2"  # public key of the Turnstile widget for getkognis.com
SMS_CODES = False  # True adds the text message code. Set SMS_CODES in the Worker's wrangler.toml too
SERVICE_LIVE = False  # set to True once the kognis-demo Worker is deployed; until then no page mentions the demos
ON = SERVICE_LIVE and bool(TURNSTILE_SITE_KEY)

# id, name, page of the product. The ids match src/demos.ts in the Worker.
DEMOS = [("analyst", "Kognis Analyst", "soc-analyst.html"), ("siem", "Kognis SIEM", "siem.html"),
         ("tune", "Kognis Tune", "tune.html")]

TITLE = "Live Demo: AI SOC Analyst, SIEM and Rule Tuning | Kognis"
DESC = f"See Kognis Analyst, SIEM and Tune in your browser. Confirm your work email{" and phone" if SMS_CODES else ""}, get a demo login for 24 hours, and explore a full sample company."

COUNTRIES = json.loads((pathlib.Path(__file__).parent / "countries.json").read_text())


def link_for(page):
    """The demo link of a product page, or None."""
    return next((f"demo.html?product={i}" for i, _, p in DEMOS if ON and p == page), None)


def hero_button(page):
    href = link_for(page)
    return f'\n          <a class="btn btn--secondary btn--lg" href="{href}">See the live demo</a>' if href else ""


def field(fid, label, control, hint=""):
    h = f'\n            <span class="field__hint" id="{fid}-hint">{hint}</span>' if hint else ""
    return f"""          <div class="field">
            <label for="{fid}">{label}</label>{h}
            {control}
            <span class="field__error" id="{fid}-error" aria-live="polite"></span>
          </div>"""


def text_input(fid, kind="text", more="", hint=False):
    return f'<input type="{kind}" id="{fid}" name="{fid}" required aria-describedby="{fid + "-hint " if hint else ""}{fid}-error" {more}>'


CODE = 'inputmode="numeric" autocomplete="one-time-code" maxlength="6" pattern="[0-9]{6}" class="code-input"'

PHONE_STEP = f"""          <form id="step-phone" novalidate hidden>
{field("phone-code", "Code from the text message", text_input("phone-code", more=CODE, hint=True), "We sent you 6 digits.")}
          <button type="submit" class="btn btn--primary btn--lg">Confirm phone</button>
          <button type="button" class="btn btn--ghost btn--lg" data-resend>Send a new code</button>
          </form>

""" if SMS_CODES else ""

DEMO_MAIN = f"""  <main id="main">
    <section class="page container">
      <div class="page__head">
        <span class="eyebrow">Live demo</span>
        <h1>See <span id="demo-title">Kognis</span> at work, in your browser</h1>
        <p class="lede">Explore a full sample company with a guided tour. Confirm your work email{" and phone" if SMS_CODES else ""}, and we email you a personal demo link that works for 24 hours.</p>
      </div>

      <div class="contact-layout" id="demo" data-api="{API}" data-sitekey="{TURNSTILE_SITE_KEY}">
        <div class="form demo-steps">
          <ol class="demo-progress" aria-label="Steps">
            <li aria-current="step">Your details</li>
            <li>Email code</li>
{"            <li>Phone code</li>" + chr(10) if SMS_CODES else ""}            <li>Your demo</li>
          </ol>
          <p class="form__status" id="demo-status" role="status" aria-live="polite"></p>
          <noscript><p>The demo needs JavaScript. You can also write to <a href="mailto:admin@getkognis.com">admin@getkognis.com</a>.</p></noscript>

          <form id="step-start" novalidate>
          <fieldset class="field demo-choice" id="products" aria-describedby="products-error">
            <legend>Which demos do you want to see?</legend>
            {"".join(f'<label class="check-row"><input type="checkbox" name="products" value="{i}"> <span>{n}</span></label>' for i, n, _ in DEMOS)}
            <span class="field__error" id="products-error" aria-live="polite"></span>
          </fieldset>
          <p class="demo-only" id="demo-only" hidden>This sign-up is for the <strong id="only-name"></strong> demo. <a href="demo.html">Choose other demos</a></p>
{field("name", "Full name", text_input("name", more='autocomplete="name" maxlength="80"'))}
{field("company", "Company name", text_input("company", more='autocomplete="organization" maxlength="100"'))}
{field("email", "Company email", text_input("email", "email", 'autocomplete="email" maxlength="254"', True), "We send a code to this address. Personal mailboxes such as Gmail are not accepted.")}
          <div class="field">
            <label for="phone">Phone number</label>
            <span class="field__hint" id="phone-hint">{"We text a code to this number." if SMS_CODES else "With its country code. We do not send a code to it."}</span>
            <div class="phone-row">
              <select id="country" name="country" aria-label="Country code" autocomplete="country">
                <option value="">Country code</option>
                {"".join(f'<option value="{c}">{n} (+{d})</option>' for c, n, d in COUNTRIES)}
              </select>
              {text_input("phone", "tel", 'autocomplete="tel-national" maxlength="24"', True)}
            </div>
            <span class="field__error" id="phone-error" aria-live="polite"></span>
          </div>
          <label class="check-row"><input type="checkbox" id="contact" name="contact"> <span>Kognis may contact me about this demo. <span class="field__opt">(optional)</span></span></label>
          <div class="field">
            <div id="captcha"></div>
            <span class="field__error" id="captcha-error" aria-live="polite"></span>
          </div>
          <button type="submit" class="btn btn--primary btn--lg">Send my email code</button>
          <p class="form__footnote">We keep your details and record which demo pages you open, to see who tries Kognis and which features matter to them. <a href="privacy.html#demo">How we use this data</a></p>
          </form>

          <form id="step-email" novalidate hidden>
{field("email-code", "Code from the email", text_input("email-code", more=CODE, hint=True), "We sent you 6 digits.")}
          <button type="submit" class="btn btn--primary btn--lg">Confirm email</button>
          <button type="button" class="btn btn--ghost btn--lg" data-resend>Send a new code</button>
          <p class="form__footnote">Nothing there? Look in the spam folder. The code works for 15 minutes.</p>
          </form>

{PHONE_STEP}          <div id="step-login" hidden>
            <h2>Your demo is ready</h2>
            <p id="made-mail"></p>
            <p>You can also sign in with this demo login. It is shown only once. The link and the login are destroyed after 24 hours.</p>
            <dl class="demo-login"><dt>Demo user</dt><dd id="made-user"></dd><dt>Demo password</dt><dd id="made-pass"></dd><dt>Works until</dt><dd id="made-until"></dd></dl>
            <button type="button" class="btn btn--primary btn--lg" id="open-demo">Open the demo</button>
            <button type="button" class="btn btn--secondary btn--lg" id="copy-login">Copy login</button>
          </div>

          <div id="step-back" hidden>
            <h2>You are signed in</h2>
            <p>Your demo works until <span id="back-until"></span>.</p>
            <div class="form__ways" id="back-demos"></div>
          </div>
        </div>

        <aside class="contact-aside" aria-label="Sign in with a demo login">
          <form class="card" id="sign-in" novalidate>
            <h2 class="contact-aside__title">Already have a demo login?</h2>
{field("username", "Demo user", text_input("username", more='autocomplete="username" autocapitalize="none" spellcheck="false" maxlength="60"'))}
{field("password", "Demo password", text_input("password", "password", 'autocomplete="current-password" maxlength="40"'))}
            <button type="submit" class="btn btn--secondary">Sign in</button>
          </form>
          <div class="card">
            <h2 class="contact-aside__title">What you will see</h2>
            <p class="contact-aside__text">A clickable tour with made-up data. <span data-about="analyst">In <a href="soc-analyst.html">Kognis Analyst</a>, 23 alerts from three tools become one case. </span><span data-about="siem">In <a href="siem.html">Kognis SIEM</a>, the AI investigates an attack and proves its findings. Kognis SIEM is still in development, so its demo shows the planned product. </span><span data-about="tune">In <a href="tune.html">Kognis Tune</a>, noisy rules get fixed and tested on past alerts.</span></p>
          </div>
        </aside>
      </div>
    </section>

    <div class="demo-stage" id="demo-stage" role="dialog" aria-modal="true" aria-label="Product demo" hidden>
      <div class="demo-stage__bar">
        <strong>Kognis demo</strong>
        <div class="demo-stage__tabs" id="stage-demos"></div>
        <span id="stage-left"></span>
        <button type="button" class="btn btn--secondary" id="stage-close">Close demo</button>
      </div>
      <div class="demo-stage__view" id="stage-view"></div>
    </div>
  </main>"""

TWILIO = ' <a href="https://www.twilio.com/en-us/legal/privacy" rel="noopener">Twilio</a>, a US company, sends the text message and receives your number for that.' if SMS_CODES else ""

PRIVACY = f"""        <h2 id="demo">Product demos</h2>
        <p>To open a <a href="demo.html">product demo</a> you give your full name, company name, company email and phone number. We confirm the email address{" and the number with a code each" if SMS_CODES else " with a code"}, then make a demo login and email you a personal demo link. The link holds a random key that belongs to your sign-up, and none of your details. The username, the password and the link are destroyed after 24 hours.</p>
        <p>While you use a demo we record which of its pages you open, when, for how long, and how many times you click. We do not record what you type. We use this to know who is trying Kognis and which features matter to them. We contact you about the demo only if you ticked the box that allows it.</p>
        <p>We keep your details and your demo visits for 12 months and then delete them. A sign-up that you do not finish is deleted within two days. To see, correct or delete your data earlier, write to <a href="mailto:admin@getkognis.com">admin@getkognis.com</a>.</p>
        <p>The data is stored with Cloudflare, a US company. <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Cloudflare Turnstile</a> checks on the demo page that you are not a robot and looks at technical details of your browser and your IP address to do so.{TWILIO} To limit abuse we count sign-ups per network for up to three days, under a one-way code instead of the IP address.</p>
        <p>Your demo sign-in is kept in the browser tab and is gone when you close it.</p>
"""
