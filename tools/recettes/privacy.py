"""Privacy policy in English (privacy.html), translated from the app's French policy
(water/apps/mobile/src/domain/privacyPolicy.ts, Version 1.3 of 2 December 2026).
Keep the two in step: when the French text changes, update this translation."""
import re
from pages import e, head, header, footer, p_home

CONTACT = "contact@hectorone.fr"
PUBLISHER = "Hecto.JSON"
VERSION = "Version 1.3 · effective 2 December 2026"

SUMMARY = [
    "Your profile, meals and hydration tracking are stored on your device.",
    "Meal photos are sent for analysis and are not kept by us afterwards.",
    "Your data is never sold, rented or used for advertising.",
    "You can export your data and delete your account at any time.",
]

SECTIONS = [
    ("1. Data controller", [
        ("p", f"The data controller is the publisher of the app, {PUBLISHER}, hereinafter “we”."),
        ("p", f"Contact for any question about your data: {CONTACT}."),
    ]),
    ("2. Scope", [
        ("p", "This policy applies to the mobile app and its related services. It is drawn up in accordance with Regulation (EU) 2016/679 (“GDPR”) and the amended French Data Protection Act No. 78-17 of 6 January 1978 (“Informatique et Libertés”)."),
    ]),
    ("3. Data processed, purposes and legal bases", [
        ("h3", "3.1 User account"),
        ("p", "Email address, first name, last name (optional), Google or Apple sign-in identifier. Purpose: creating and managing your account. Legal basis: performance of the contract (Art. 6.1.b GDPR)."),
        ("h3", "3.2 Profile and tracking data"),
        ("p", "Sex, age, height, weight, goals, amount of water drunk, meal history, physical activity from Health Connect. This data is stored on your device. Some of it is health data within the meaning of Article 9 GDPR: it is processed on the basis of your explicit consent (Art. 9.2.a), which you can withdraw at any time."),
        ("h3", "3.3 Meal analysis"),
        ("p", "Meal photo, optional description, and the profile details needed for the calculation (sex, weight), together with a technical device identifier. Purpose: estimating the composition of the meal (water, salt, nutrients, energy). Legal basis: explicit consent (Art. 9.2.a). The photo is not kept on our servers after the analysis."),
        ("h3", "3.4 Location and weather"),
        ("p", "Geographic coordinates, sent from your device to the Open-Meteo weather service, without any identifier. Purpose: knowing the day’s temperature to adjust your water goal. Legal basis: consent (Art. 6.1.a). The coordinates are neither sent to our servers nor linked to your account."),
        ("h3", "3.5 Reminders"),
        ("p", "Reminders you have turned on (weekly summary, heatwave, meals). They are scheduled on your device; no data is sent to deliver them. Legal basis: consent (Art. 6.1.a)."),
        ("h3", "3.6 Security and proper operation"),
        ("p", "Technical logs (IP address, date, request type, duration), number of analyses per day. Purposes: service security, abuse prevention, cost control. Legal basis: legitimate interest (Art. 6.1.f)."),
        ("h3", "3.7 Body progress photos"),
        ("p", "Photos you take of your body in the Body page, to compare your progress. They are stored only on your device: they are never sent to our servers or to meal analysis, and are not included in the export. Legal basis: explicit consent (Art. 9.2.a), asked for separately before the first photo. You can erase them in one tap (“Erase photos”), which also withdraws this consent."),
        ("h3", "3.8 Contributions and contact"),
        ("p", "Error reports and messages sent. Purpose: improving the service and answering your requests. Legal basis: legitimate interest (Art. 6.1.f)."),
        ("h3", "3.9 Website sign-up (hylensia.fr)"),
        ("p", f"Email address you send us to join the beta or the launch waiting list. Purpose: inviting you to the beta and telling you about the launch. Legal basis: consent (Art. 6.1.a). You can unsubscribe at any time by writing to {CONTACT}."),
    ]),
    ("4. Retention periods", [
        ("table", ("Data", "Period"), [
            ("Account", "Until the account is deleted, then erased within 30 days"),
            ("Profile, meals, tracking", "On the device, until you delete it or uninstall the app"),
            ("Meal photo", "Not kept by us; up to 30 days at the analysis provider, for security purposes"),
            ("Body progress photos", "On the device only, until you erase them, delete your data or uninstall the app"),
            ("Geographic coordinates", "Not kept by us"),
            ("Technical logs", "12 months at most"),
            ("Website sign-up email", "Until 6 months after launch, then deleted"),
        ]),
    ]),
    ("5. Recipients and processors", [
        ("p", "Your data is accessible only to authorised persons and to our processors, bound by a contract compliant with Article 28 GDPR:"),
        ("list", [
            "the host of our servers;",
            "OpenAI, analysis of meal photos;",
            "Google, “Continue with Google” sign-in;",
            "Apple, “Sign in with Apple”;",
            "Open-Meteo, the day’s weather (coordinates only, without identifier).",
        ]),
    ]),
    ("6. Transfers outside the European Union", [
        ("p", "Some providers may process data in the United States. These transfers are covered by the adequacy decision on the EU–US Data Privacy Framework or, failing that, by the standard contractual clauses adopted by the European Commission."),
    ]),
    ("7. No sale and no advertising", [
        ("p", "Your data is not sold, rented or transferred, and is not used for advertising. No decision producing legal effects concerning you is made solely on the basis of automated processing."),
    ]),
    ("8. Security", [
        ("p", "Exchanges are encrypted (HTTPS/TLS). Access to the servers is restricted and logged. We apply the principle of data minimisation: only the data needed for each feature is sent."),
    ]),
    ("9. Your rights", [
        ("p", "You have the rights of access, rectification, erasure, restriction, portability and objection, as well as the right to withdraw your consent at any time, without affecting the lawfulness of processing carried out before. You can also set out instructions on what happens to your data after your death."),
        ("p", f"To exercise these rights: from the Settings (export, account deletion) or by email to {CONTACT}. You will receive an answer within one month."),
        ("p", "You can lodge a complaint with the French data protection authority (CNIL), 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, France, www.cnil.fr."),
    ]),
    ("10. Minors", [
        ("p", "The app is intended for people aged 15 and over. Below that age, use requires the consent of the holder of parental authority."),
    ]),
    ("11. Trackers", [
        ("p", "The app uses no advertising trackers and no third-party audience measurement tools. The only data stored on the device is what it needs to work."),
    ]),
    ("12. General information", [
        ("p", "The information provided by the app is general guidance. It is not medical advice and does not replace consulting a health professional."),
        ("p", "The daily water goal is a benchmark for a healthy person. It adjusts to heat, exercise, and the salt and protein in your meals beyond a usual day: it is an adjustment, not a measure of thirst. If your doctor limits how much you drink or the salt you eat (kidney or heart disease…), follow their advice rather than the app’s goal."),
    ]),
    ("13. Changes", [
        ("p", "This policy may be updated. In the event of a substantial change, you will be informed in the app before it takes effect."),
        ("p", "This is a translation of the French privacy policy. In case of difference, the French version prevails."),
    ]),
]

CSS = """
/* ===== Privacy policy ===== */
.pv { max-width: 780px; padding-block: clamp(30px, 5vw, 60px); }
.pv h1 { font-size: clamp(32px, 4.4vw, 48px); letter-spacing: -0.03em; }
.pv .ver { color: var(--faint); margin: 8px 0 26px; font-size: 14px; }
.pv section, .pv .sum { padding: 22px; margin-bottom: 14px; border-radius: 20px; background: var(--panel); border: 1px solid var(--line); }
.pv h2 { font-size: 20px; margin-bottom: 8px; letter-spacing: -0.01em; }
.pv h3 { font-size: 16px; margin: 16px 0 4px; color: var(--aqua); }
.pv p, .pv li { color: var(--soft); font-size: 15.5px; line-height: 1.6; }
.pv p { margin: 8px 0; }
.pv ul { padding-left: 20px; list-style: disc; }
.pv table { width: 100%; border-collapse: collapse; font-size: 14.5px; }
.pv th, .pv td { text-align: left; vertical-align: top; padding: 9px 6px; border-top: 1px solid var(--line); color: var(--soft); }
.pv th { color: var(--faint); font-weight: 600; }
.pv .fr-link { margin-top: 20px; font-size: 14px; }
"""

def block(b):
    k = b[0]
    if k == "p": return f"<p>{e(b[1])}</p>"
    if k == "h3": return f"<h3>{e(b[1])}</h3>"
    if k == "list": return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in b[1]) + "</ul>"
    hd, rows = b[1], b[2]
    return f"<table><thead><tr><th>{e(hd[0])}</th><th>{e(hd[1])}</th></tr></thead><tbody>" + "".join(f"<tr><td>{e(a)}</td><td>{e(c)}</td></tr>" for a, c in rows) + "</tbody></table>"

def page(SITE):
    src = "privacy.html"
    secs = "\n".join(f'    <section><h2>{e(t)}</h2>{"".join(block(b) for b in bl)}</section>' for t, bl in SECTIONS)
    html = head("en", src, "https://api.hectorone.fr/privacy", "Privacy policy | Hylens IA",
                "Privacy policy of the Hylens IA app: what data is processed, why, for how long, and your rights.") \
        .replace('<link rel="alternate" hreflang="fr" href="https://www.hylensia.fr/https://api.hectorone.fr/privacy">', '<link rel="alternate" hreflang="fr" href="https://api.hectorone.fr/privacy">') \
        .replace('<link rel="alternate" hreflang="x-default" href="https://www.hylensia.fr/privacy.html">', '<link rel="alternate" hreflang="x-default" href="https://www.hylensia.fr/privacy.html">')
    hd = re.sub(r'<a class="lang" href="[^"]*"', '<a class="lang" href="https://api.hectorone.fr/privacy"', header("en", src, "fr/index.html", None))
    html = re.sub(r'<link rel="alternate" hreflang="fr" href="[^"]*">', '<link rel="alternate" hreflang="fr" href="https://api.hectorone.fr/privacy">', html)
    html += hd + f"""
<main class="wrap pv">
  <span class="eyebrow">Hylens IA</span>
  <h1>Privacy policy</h1>
  <p class="ver">{e(VERSION)}</p>
  <div class="sum"><h2>In short</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in SUMMARY)}</ul></div>
{secs}
  <p class="fr-link"><a href="https://api.hectorone.fr/privacy" hreflang="fr">Version française</a> · {e(PUBLISHER)} · {e(CONTACT)}</p>
</main>""" + footer("en", src)
    (SITE / src).write_text(html)
