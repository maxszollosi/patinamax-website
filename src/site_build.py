"""Builds the static patinamax.com site into ./site from the page bodies below."""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
UPDATED = "December 9, 2026"
EMAIL = "hello@patinamax.com"


def page(path, title, description, body, current=""):
    depth = path.count("/")
    root = "../" * depth if depth else "./"
    body = body.replace('href="/', f'href="{root}')
    def nav_link(href, label, key, extra=""):
        cur = ' aria-current="page"' if key == current else ""
        cls = f' class="{extra}"' if extra else ""
        return f'<a href="{href}"{cur}{cls}>{label}</a>'

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Website for Patina Max, a free climbing gear tracker app: home page, privacy policy, terms of use and support FAQ. Calm chalk-and-ink design with an Alpine blue privacy band and an example gear tag.">
<meta name="description" content="{description}">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://patinamax.com/assets/icon-512.png">
<link rel="icon" href="{root}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{root}assets/style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root}" aria-label="Patina Max home">
      <img src="{root}assets/icon-192.png" alt="" width="36" height="36">
      <span class="wordmark">Patina <span class="max">MAX</span></span>
    </a>
    <nav class="nav" aria-label="Main">
      {nav_link(root + 'support/', 'Support', 'support')}
      {nav_link(root + 'privacy/', 'Privacy', 'privacy')}
      {nav_link(root + 'terms/', 'Terms', 'terms', 'hide-sm')}
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div>
      <p>&copy; 2026 Patina Max. Made by Max.</p>
      <p>Brand and product names belong to their owners. Patina Max isn&rsquo;t affiliated with or endorsed by any gear manufacturer.</p>
    </div>
    <nav aria-label="Footer">
      <a href="{root}support/">Support</a>
      <a href="{root}privacy/">Privacy</a>
      <a href="{root}terms/">Terms</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </nav>
  </div>
</footer>
</body>
</html>
"""
    out = SITE / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def vid(name, label):
    return (f'<div class="phone"><video muted playsinline loop autoplay preload="metadata" '
            f'poster="media/{name}.jpg" aria-label="{label}"><source src="media/{name}.mp4" type="video/mp4"></video></div>')


HOME = f"""
<div class="home">
<section class="x-hero" style="padding-bottom:0">
  <h1 class="reveal">Every piece of gear has a story.</h1>
  <p class="sub reveal">The free gear log for climbers.</p>
  <span class="x-cta reveal"><span class="dot" aria-hidden="true"></span>Coming soon to Google Play</span>
  <div class="x-stage reveal">{vid('wall', 'The gear room: a wall of gear photos with a status summary')}</div>
</section>

<section class="x-feature">
  <div class="wrap">
    <div class="copy reveal">
      <h2>Snap the label. It fills in the rest.</h2>
      <p>Patina Max reads the tag on your phone and suggests the details. You just confirm.</p>
    </div>
    <div class="media reveal">{vid('add', 'Adding a rope: the app reads the label and suggests type, date and serial')}</div>
  </div>
</section>

<section class="x-feature x-dark flip">
  <div class="wrap">
    <div class="copy reveal">
      <h2>Watch your gear earn its patina.</h2>
      <p>Add photos over the years and see first and now, side by side.</p>
    </div>
    <div class="media reveal">{vid('patina', 'First vs now: the same rope photographed new and years later')}</div>
  </div>
</section>

<section class="x-feature">
  <div class="wrap">
    <div class="copy reveal">
      <h2>Knows when to look closer.</h2>
      <p>Big falls, inspections, lifespans. Every reminder shows why. It never says &ldquo;safe&rdquo;.</p>
    </div>
    <div class="media reveal">{vid('attention', 'A rope flagged after a big fall, with the reason and its source')}</div>
  </div>
</section>

<section class="x-feature flip" style="padding-top:0">
  <div class="wrap">
    <div class="copy reveal">
      <h2>Lend it. Get it back.</h2>
      <p>Know who has your draws, and send a friendly nudge when it&rsquo;s time.</p>
    </div>
    <div class="media reveal">{vid('lend', 'Quickdraws marked as lent to a friend on the gear wall')}</div>
  </div>
</section>

<div class="x-photos reveal" aria-hidden="true">
  <img src="media/rope-worn.jpg" alt="" loading="lazy">
  <img src="media/shoes.jpg" alt="" loading="lazy">
  <img src="media/quickdraws.jpg" alt="" loading="lazy">
</div>

<section class="x-privacy">
  <h2 class="reveal">No account. No ads. No&nbsp;tracking.</h2>
  <p class="reveal">Your gear and photos stay on your phone.</p>
</section>

<section class="x-end">
  <img class="reveal" src="assets/icon-512.png" alt="Patina Max app icon">
  <h2 class="reveal">Patina Max</h2>
  <p class="reveal">Free. Coming soon to Google Play. iPhone to follow.</p>
  <p class="x-fine">Shown with sample gear and photos. Patina Max keeps records; it doesn&rsquo;t inspect or certify gear. Always inspect your gear and follow its instructions.</p>
</section>
</div>
<script>
{{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vids = [...document.querySelectorAll('.phone video')];
  if (reduce) vids.forEach(v => {{ v.removeAttribute('autoplay'); v.pause(); }});
  const seen = new IntersectionObserver(es => es.forEach(e => {{
    if (e.isIntersecting) {{ e.target.classList.add('in'); seen.unobserve(e.target); }}
  }}), {{ threshold: 0.15 }});
  document.querySelectorAll('.reveal').forEach(el => seen.observe(el));
  const play = new IntersectionObserver(es => es.forEach(e => {{
    const v = e.target;
    if (reduce) return;
    if (e.isIntersecting) {{ const p = v.play(); if (p) p.catch(() => {{}}); }} else v.pause();
  }}), {{ threshold: 0.25 }});
  vids.forEach(v => play.observe(v));
}}
</script>
"""

PRIVACY = f"""
<div class="doc">
  <div class="wrap">
    <h1>Privacy Policy</h1>
    <p class="meta">Last updated {UPDATED}</p>

    <div class="summary">
      <h2>The short version</h2>
      <ul>
        <li>No account, no ads, no analytics, no tracking.</li>
        <li>Your gear list, photos and history are stored on your phone. We don&rsquo;t receive them.</li>
        <li>On Android, the label reader uses a Google library that runs on your phone. Your photos and label text stay on the phone; the library itself may send Google basic technical diagnostics.</li>
        <li>Backups and messages to friends only go where you send them.</li>
        <li>Deleting the app, or using Erase everything, removes your data from the phone.</li>
      </ul>
    </div>

    <h2>Who we are</h2>
    <p>Patina Max (&ldquo;the app&rdquo;, &ldquo;we&rdquo;) is a free app made by an independent developer. You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>What the app stores, and where</h2>
    <p>Everything you add is saved on your device only: gear details, dates, inspection and incident records, notes, photos, your wishlist, lending records, your gear mark and your settings. We don&rsquo;t run servers that store this information, and we can&rsquo;t see it.</p>

    <h2>Camera and photos</h2>
    <p>The app asks for camera access so you can photograph your gear and its labels. You can also choose photos from your library, or skip photos completely. Photos are saved inside the app on your device and are never uploaded by us.</p>

    <h2>Reading gear labels</h2>
    <p>When you photograph a label, the app reads the text on your phone to suggest details such as the brand, manufacture date or serial number. You confirm every suggestion before it&rsquo;s saved.</p>
    <p>On Android this uses Google&rsquo;s ML Kit text recognition, which runs on the device. The images and the text it reads are processed on your phone. Google&rsquo;s library may send Google limited technical information about the library itself, such as device type, app version and performance data, as described in <a href="https://developers.google.com/ml-kit/android-data-disclosure">Google&rsquo;s ML Kit data disclosure</a>. This never includes your photos or the text read from them. On iPhone, label reading uses Apple&rsquo;s on-device text recognition.</p>

    <h2>Notifications</h2>
    <p>Reminders are scheduled on your phone. No reminder content passes through our servers. You can change or turn off reminders in the app&rsquo;s Settings or your phone&rsquo;s settings.</p>

    <h2>Backups, exports and messages</h2>
    <p>When you save a backup, export your gear list or message a friend about borrowed gear, the app creates the file or message and hands it to the place you choose, such as Google Drive, email or a messaging app. From there, that service&rsquo;s own privacy policy applies. We never receive a copy.</p>

    <h2>What we don&rsquo;t do</h2>
    <ul>
      <li>We don&rsquo;t require an account or collect your name, email or location in the app.</li>
      <li>We don&rsquo;t use advertising, analytics or tracking tools.</li>
      <li>We don&rsquo;t sell or share personal information.</li>
      <li>The app doesn&rsquo;t ask for access to your contacts. Friends&rsquo; names are only the ones you type in.</li>
    </ul>

    <h2>In-app purchases</h2>
    <p>If optional tips are added in the future, payments will be handled entirely by Google Play or the Apple App Store. We&rsquo;ll receive no payment card details.</p>

    <h2>Emailing us</h2>
    <p>If you email us, we&rsquo;ll receive your email address and whatever you choose to include, and use it only to reply to you. Our email is handled by Google (Gmail).</p>

    <h2>This website</h2>
    <p>patinamax.com doesn&rsquo;t use cookies, analytics or ads. It&rsquo;s hosted on GitHub Pages, and GitHub may log basic technical information such as IP addresses for security, as described in <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub&rsquo;s privacy statement</a>.</p>

    <h2>Deleting your data</h2>
    <p>You control your data. Use Settings &rarr; Erase everything in the app (erased data can be restored from Recently erased for 30 days, then it&rsquo;s gone), or simply uninstall the app, which removes everything stored by it. Backup files you&rsquo;ve saved elsewhere stay there until you delete them.</p>

    <h2>Children</h2>
    <p>Patina Max isn&rsquo;t directed at children under 13, and we don&rsquo;t knowingly collect information from them.</p>

    <h2>Changes</h2>
    <p>If this policy changes, we&rsquo;ll update this page and the date above. For important changes, we&rsquo;ll also let you know in the app.</p>

    <h2>Contact</h2>
    <p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</div>
"""

TERMS = f"""
<div class="doc">
  <div class="wrap">
    <h1>Terms of Use</h1>
    <p class="meta">Last updated {UPDATED}</p>

    <div class="summary">
      <h2>The short version</h2>
      <ul>
        <li>Patina Max is a record-keeping tool. It doesn&rsquo;t inspect, certify or approve gear.</li>
        <li>You&rsquo;re responsible for inspecting your gear and deciding whether to use it.</li>
        <li>The manufacturer&rsquo;s current instructions always come first.</li>
        <li>The app is free and provided as is.</li>
      </ul>
    </div>

    <h2>1. About these terms</h2>
    <p>These terms apply when you use the Patina Max app and this website. By using the app, or by tapping &ldquo;I agree&rdquo; when you first open it, you agree to these terms. If you don&rsquo;t agree, please don&rsquo;t use the app. Patina Max is made by an independent developer, who you can reach at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>2. What the app is, and isn&rsquo;t</h2>
    <p>Patina Max is a personal tool for keeping records about your climbing equipment: what you own, its dates, inspections, incidents and notes. It is not an inspection service, a certification, training, or professional advice. A reminder, a status or the absence of one never means a piece of equipment is safe to use.</p>

    <h2>3. Where guidance comes from</h2>
    <p>Lifespans, inspection intervals and other guidance in the app are summaries of information that manufacturers and other organizations have published, with links to the sources. That information can change, may be incomplete, and may not cover your exact product. The manufacturer&rsquo;s current instructions for your product always take priority over anything in the app.</p>

    <h2>4. Your responsibility</h2>
    <p>You are responsible for inspecting your equipment before use, learning how to use it correctly, following the manufacturer&rsquo;s instructions, and deciding whether any piece of equipment is fit to use. You are also responsible for the accuracy of the information you enter. When in doubt, retire the equipment or ask the manufacturer or a qualified person.</p>

    <h2>5. Climbing is dangerous</h2>
    <p>Climbing and related activities can cause serious injury or death, even with good equipment and good practice. You take part in them at your own risk.</p>

    <h2>6. No warranty</h2>
    <p>The app is free and provided &ldquo;as is&rdquo; and &ldquo;as available&rdquo;, without warranties of any kind, express or implied, including that it will be accurate, complete, error-free or uninterrupted, to the fullest extent the law allows.</p>

    <h2>7. Limits on liability</h2>
    <p>To the fullest extent the law allows, the developer of Patina Max won&rsquo;t be liable for any indirect, incidental, special or consequential damages, or for any injury, loss or damage arising from your use of the app or your reliance on it, or from equipment decisions you make. Where liability can&rsquo;t be excluded, it&rsquo;s limited to the amount you paid for the app or in-app purchases in the twelve months before the claim. Nothing in these terms limits liability that can&rsquo;t be limited by law.</p>

    <h2>8. Your data</h2>
    <p>Your records are stored on your device. You&rsquo;re responsible for keeping backups if you want them. See the <a href="/privacy/">Privacy Policy</a> for details.</p>

    <h2>9. Tips</h2>
    <p>If optional tips or supporter purchases are offered, they&rsquo;re voluntary, they never unlock safety features, and refunds are handled under the rules of the app store you bought through.</p>

    <h2>10. Brands</h2>
    <p>Brand and product names in the app are used only to identify equipment and belong to their owners. Patina Max isn&rsquo;t affiliated with or endorsed by any gear manufacturer.</p>

    <h2>11. Changes and general terms</h2>
    <p>We may update these terms. If we make an important change, we&rsquo;ll update the date above and ask you to agree again in the app. These terms are governed by the laws of the State of California, USA. If any part of these terms is found unenforceable, the rest still applies.</p>

    <h2>Contact</h2>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</div>
"""

FAQ = [
    ("Is Patina Max really free?",
     "Yes. There are no ads, no subscription and no paywall. If optional tips are added later, they&rsquo;ll never unlock safety features."),
    ("Do I need an account?",
     "No. Open the app and start adding gear. There&rsquo;s nothing to sign up for."),
    ("Where is my data stored?",
     "On your phone. Your gear, photos and history never leave it unless you save a backup or share something yourself. See the <a href=\"/privacy/\">privacy policy</a>."),
    ("How do I move my gear to a new phone?",
     "In Settings, tap Save a backup and save the file somewhere you can reach from the new phone, like Google Drive. On the new phone, install Patina Max, go to Settings &rarr; Restore from a backup and pick that file. Photos are included."),
    ("Does it work without signal?",
     "Yes. Everything works without signal, including reading gear labels, so you can use it at the crag."),
    ("Why doesn&rsquo;t the app ever say my gear is safe?",
     "Because only a hands-on inspection can tell you that. The app tracks age, history and manufacturer guidance, and tells you when something needs attention, but it can&rsquo;t see your gear."),
    ("How are reminders decided?",
     "From the manufacturer&rsquo;s published guidance where we have it, your own inspection schedule, and anything you&rsquo;ve logged, like a big fall. Every reminder shows its reason and its source."),
    ("I think some guidance is wrong or out of date.",
     f"Please email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> with the product and a link to the manufacturer&rsquo;s current information. Manufacturers update their guidance, and the app may not reflect every change right away. Every reminder names its source, so you can always check the manufacturer&rsquo;s current information yourself, and your gear&rsquo;s own instructions come first. Reports help us fix things sooner."),
    ("How do I delete everything?",
     "Settings &rarr; Erase everything. It takes a few confirmation steps and offers a backup first. Erased data can be restored for 30 days from Recently erased; after that it&rsquo;s gone. Uninstalling the app also removes everything."),
    ("Is there an iPhone version?",
     "Android comes first. An iPhone version is planned."),
]

faq_html = "\n".join(
    f"      <details>\n        <summary>{q}</summary>\n        <p>{a}</p>\n      </details>" for q, a in FAQ
)

SUPPORT = f"""
<div class="doc">
  <div class="wrap">
    <h1>Support</h1>
    <p class="meta">Questions, bugs, ideas or gear guidance that looks wrong: we&rsquo;d like to hear it.</p>

    <div class="contact-card">
      <p style="margin:0">Email</p>
      <a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
      <p style="margin:6px 0 0">We read every message, and replies can take a few days. If you&rsquo;re reporting a problem, please include your phone model and the app version (Settings &rarr; About), and what you tapped before it happened. A screenshot helps a lot.</p>
    </div>

    <h2>Common questions</h2>
{faq_html}

    <p class="safety-note" style="margin-top:40px"><strong>Not sure about a piece of gear?</strong> We can&rsquo;t assess equipment by email. Follow the manufacturer&rsquo;s instructions, contact the manufacturer directly, or ask a qualified person. When in doubt, retire it.</p>
  </div>
</div>
"""

NOT_FOUND = """
<div class="doc">
  <div class="wrap">
    <h1>Page not found</h1>
    <p class="meta">This page doesn&rsquo;t exist, or it&rsquo;s been moved.</p>
    <p><a href="/">Back to the home page</a></p>
  </div>
</div>
"""

if __name__ == "__main__":
    # index.html is hand-built (site/index.html + assets/home.css + assets/home.js)
    page("privacy/index.html", "Privacy Policy — Patina Max",
         "How Patina Max handles your information: no account, no tracking, your gear and photos stay on your phone.",
         PRIVACY, "privacy")
    page("terms/index.html", "Terms of Use — Patina Max",
         "Terms of use for the Patina Max app and website.", TERMS, "terms")
    page("support/index.html", "Support — Patina Max",
         "Get help with Patina Max: contact, backups, moving to a new phone and common questions.", SUPPORT, "support")
    page("404.html", "Page not found — Patina Max", "Page not found.", NOT_FOUND)
    (SITE / "CNAME").write_text("patinamax.com\n")
    (SITE / ".nojekyll").write_text("")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://patinamax.com/sitemap.xml\n")
    urls = ["", "privacy/", "terms/", "support/"]
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>https://patinamax.com/{u}</loc></url>\n" for u in urls)
        + "</urlset>\n")
    print("built")
