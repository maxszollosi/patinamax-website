# patinamax.com: deploy notes (for Claude Code)

The website is a plain static site in `site/`. The home page (`site/index.html`, `site/assets/home.css`, `site/assets/home.js`) is hand-built; the scroll effects use GSAP and ScrollTrigger, self-hosted in `site/assets/js/`. The Privacy, Terms, Support and 404 pages come from `src/site_build.py`: edit it, run `python3 src/site_build.py`, and commit the result. There are no build tools, analytics, cookies or external requests; the font is self-hosted.

## 1. Put it on GitHub Pages (free)

1. Create a new **public** repo called `patinamax-website` on Max's GitHub account. GitHub Pages on the free plan needs a public repo; the app repo stays private.
2. Publish the `site/` folder. The simplest setup:
   - Put the contents of `site/` at the repo root.
   - Put `src/` and this file in the repo too, and set `SITE` in the script to the repo root.
   - Enable Pages from branch `main`, folder `/ (root)`.
3. `CNAME` (containing `patinamax.com`) and `.nojekyll` are already included.
4. Check the site at `https://<username>.github.io/patinamax-website/`. The links are relative, so it works there too.

## 2. Connect patinamax.com

Max does this part in Porkbun. Walk him through it one step at a time.

1. Go to Porkbun → Domain Management → patinamax.com → DNS.
2. Delete Porkbun's default parking records for the root and `www` (ALIAS or CNAME to pixie.porkbun.com) if they are there.
3. **Don't touch the MX or TXT/SPF records.** They run the hello@patinamax.com email forwarding.
4. Add four A records for the root, with the host left blank:
   - 185.199.108.153
   - 185.199.109.153
   - 185.199.110.153
   - 185.199.111.153
5. Add a CNAME record: host `www` → `<username>.github.io`.
6. Recommended: verify the domain in GitHub (Settings → Pages → verified domains), using the TXT record GitHub gives you.
7. In the repo, go to Settings → Pages and set the custom domain to `patinamax.com`.
8. Tick **Enforce HTTPS** once the certificate is ready. This can take up to about an hour.

## 3. Already checked (Dec 10)

- Privacy, "Reading gear labels": updated to match the app (ML Kit reporting is at Google's default, never the photo or its text).
- Terms, section 11: California is correct (Max's state).

## 4. After it's live

1. Check that these all load:
   - https://patinamax.com
   - https://patinamax.com/privacy/
   - https://patinamax.com/terms/
   - https://patinamax.com/support/
2. Check that the app's links open those pages: the safety screen and Settings → About.
3. Use https://patinamax.com/privacy/ and https://patinamax.com/support/ in the Play listing.
4. Terms and Privacy still need a lawyer's review before the public launch.

## 5. Swapping in real photos later
- Everything lives in `site/media/`. Keep the same file names and sizes and the page picks them up:
  - `dawn.jpg` (hero), `dusk.jpg` (hiking out), `hands.jpg` (Knows when to look closer): wide outdoor photos, about 1536 px wide.
  - `rope-label.jpg`: a square close-up of a rope with its label. If the label sits somewhere else in the new photo, move the scan box (`.lbl` in `site/assets/home.css`).
  - `rope.jpg` and `rope-worn.jpg`: the same rope new and worn, same framing (the drag-to-compare section).
  - `harness.jpg` also appears in the Packing section.
  - `harness`, `cams`, `helmet`, `belay`, `shoes`, `quickdraws` `.jpg`: the gear room tiles, about 900 px.
  - Phone videos: `wall`, `add`, `patina` `.mp4` with a matching `.jpg` poster.
- Then remove the "Shown with sample gear, sample brands and stand-in photos" line near the end of `site/index.html`.
