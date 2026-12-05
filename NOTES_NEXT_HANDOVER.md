# Notes for the next handover

Saved for when the owner asks for the next handover. Not part of `HANDOVER.md` yet.

## Owner photos and promo images (`images/`)

These were saved December 4 and renamed to describe each picture. When the site is updated, **use labeled placeholders that show the image file name** (for example "Photo: burger-sweet-potato-fries.jpg") wherever a photo belongs. Not every image will be used.

> Saved to the repo at the owner's request (about 2.5 MB). Two menu photos are also here; see `seven_grill_menu_current.md` for the menu as text.

| File name | What it shows |
|---|---|
| `facebook-profile-bio.jpg` | Facebook profile: "Seven Grill", 1.2K followers, bio "EAT. DRINK. CHEER. REPEAT. Your go-to neighborhood sports bar! Tasty drinks, great food and even better company." |
| `burger-sweet-potato-fries.jpg` | Burger with grilled onions and sweet potato fries on a long plate, in the kitchen. |
| `promo-quesadilla-day-thursday.jpg` | Promo: Quesadilla Day, Thursdays all day, $9.99, chicken, cheddar and chipotle ranch, dine-in only. |
| `promo-burger-days-wednesday.jpg` | Promo: Special Burger Days, all day Wednesdays, only $9.99. |
| `promo-happy-hour-2-6pm.jpg` | Promo: Happy Hour, Monday–Sunday 2–6 PM. $1 off drafts, $1 off wells, $3 off buckets. |
| `cocktail-grapefruit-logo-glass.jpg` | Orange cocktail with grapefruit slice in a glass printed with the **original line-art logo** (circle, knife, fork, flame, "Seven GRILL Sports Bar"). |
| `buffalo-chicken-wrap-fries.jpg` | Buffalo chicken wrap cut in half, with seasoned fries. |
| `nachos-burger-onion-rings.jpg` | Loaded nachos in front, with a burger and onion rings and salsa/sour cream/jalapeños behind. |
| `flyer-great-food-full-bar.jpg` | Flyer with the original line-art logo: great food, full bar, friendly staff, live sports on 10 TVs, private room available, Facebook QR code, phone and address. |
| `promo-nachos-tuesday.jpg` | Promo: Delicious Nachos, all day Tuesdays, $9.99. |
| `promo-football-specials.jpg` | Football Is Here! $14 buckets (Bud, Bud Light, Ultra), $20 buckets (NÜTRL/Surfside), 90¢ wings, $18 appetizer sampler, $10 spinach & artichoke dip, $10 chili cheese fries. Owner: runs during **any football game**. |
| `event-bike-night-dec-7.jpg` | Bike Night, Monday Dec 7, 5–8 PM, parking lot: bike show, 75¢ wings, $14 Bud Light & Ultra buckets. Owner: **one-time** event. |

### Facts found in these images

- **Happy hour:** Monday–Sunday, 2–6 PM. $1 off drafts, $1 off wells, $3 off buckets. This fills the `[HAPPY HOUR START]` / `[HAPPY HOUR END]` placeholders.
- **Weekly specials:** Tuesday Nachos $9.99 · Wednesday Burger Day $9.99 · Thursday Quesadilla Day $9.99 (dine-in only). Check these against `SPECIALS` in `index.html` during the menu update.
- **Social handle:** @SevenGrillSportsBar (on the happy hour promo).
- **Email:** SevenGrillPortCharlotte@gmail.com (on the nachos promo).
- **Phone:** 941-979-8657 on every promo, which supports it over the (239) number in the Server Playbook.
- **Original logo:** a simple line-art version (circle, crossed knife and fork, flame, "Seven GRILL Sports Bar") appears on the glassware and flyer. It's different from the brass medallion and is likely the faint logo on the printed menus.

---

## To include in the next handover

- **Done December 5: client takeover instructions** are in `OWNER_GUIDE.md` and `pdf/owner-guide.pdf` (Netlify hosting chosen by DIYSEO). Support contact: DIYSEO, 941-500-3707, DIYSEO.support@gmail.com. Originally requested as: **Create instructions for new clients to take over the site after completion.** For example: how to edit hours, menu items, prices and specials; how to swap photos; how changes go live on GitHub Pages; and who to contact for help. *(Requested by the owner, December 4.)*
- **Ask clarifying questions throughout** rather than guessing (owner's standing request).
- **Save credits:** don't process or optimize the `images/` files until they're actually placed on the site.
- **Done December 5: full-logo GIFs.** `assets/logo-lockup-flicker.gif` (medallion + lettering, transparent) and `assets/logo-full-flicker.gif` (whole original image), built by `tools/make_flame_gif.py`. Not placed on the site yet.
- **Built December 5:** Schedule tab (`schedule.html`, live NFL/NBA/MLB from ESPN's free public feed), live scores in the red ticker, photo placeholders on every special, a Bike Night card, and "Game Day Specials" (every game, not just football; every weekend is marked on the calendar for now).
- **Built December 5: manager login (`/admin`).** Sveltia CMS (Decap-compatible) with the GitHub backend, sign-in through Netlify's OAuth provider. All menu, specials, Happy Hour, hours, events and photo content moved from `index.html` into `content/*.json`; `index.html`, `schedule.html` (Game Day box) and the Server Playbook (specials strip and hours) read those files. **Before go-live:** set `repo:` in `admin/config.yml` to the owner's repo after the transfer, create the GitHub OAuth app (callback `https://api.netlify.com/auth/done`), install it in Netlify (Access & security → OAuth), and add managers as GitHub collaborators. Not editable in the forms: phone, address, page wording and layout. The site must be served over http(s) now (the pages fetch the JSON files), so opening `index.html` straight from disk shows the "didn't load" message; `tools/make_pdfs.js` serves the repo at a pretend address for this. Netlify Personal plan recommended (each save is a deploy, 15 credits).
- **Built December 5: every word editable + safeguards.** Business info (`content/business.json`) and all page wording (`content/text/*.json`, built by `tools/build_text.js` from the pages) applied at load by `assets/site-text.js`; scripted messages go through `T()`. Originals stay in the HTML, so an empty field or broken file shows the original. CMS uses `publish_mode: preview` (drafts as PRs with Netlify deploy previews, Publish to go live) and field validation. Owner chose **Netlify Pro** (business). Not editable: logo images, colors/layout, weekday/month names. **After any code change to page text, run `node tools/build_text.js`.**
- **Later (not yet): turn the owner's guide into a coded webpage.** Keep the current PDF look (see "Owner's guide PDF" below): light cream cover with the medallion, wordmark, title and DIYSEO block; site colors and fonts; linked table of contents; each section starting on a new page. On the webpage, use the **animated GIF logos for both brands**: Seven Grill `assets/logo-mark-flicker.gif` and the DIYSEO spinning-arrow `logo-small.gif` from Drive. Make the phone and email real **hyperlinks** (`tel:` and `mailto:`). **No DIYSEO website link**, because the owner is changing it.

---

## Owner's guide PDF: current state (December 5)

**Files**
- `OWNER_GUIDE.md`: the guide text (source). Edit the words here.
- `tools/make_owner_guide.py`: builds the PDF. Run it from the repo root with `python3 tools/make_owner_guide.py`. It turns the markdown into HTML, prints the PDF with Playwright and Chromium, renders the cover separately and merges it in with `pypdf`, and fills in table-of-contents page numbers in a second pass using named destinations.
- `pdf/owner-guide.pdf`: the output. 20 pages: the cover (labeled "Cover" in PDF viewers, no footer or page number), then pages 1–19 with the table of contents first.
- `assets/diyseo-logo-wide.png`: the DIYSEO logo with a transparent background (692×283). It is an exact copy of `form-header-logo.png` from the DIYSEOsupport/intake-form repo, used unedited on the cover and in the footer.
- `assets/diyseo-logo.png`: the round DIYSEO logo. It is not used anymore and can be deleted if nothing else needs it.
- `assets/logo-mark.png` and `assets/wordmark.webp`: the Seven Grill medallion and lettering on the cover. The wordmark shows faint specks on the light background. The specks are in the owner's image and were left unedited, so ask the owner for a cleaner copy.
- The DIYSEO slogan source is `slogan-email.png` (on Drive). It is not in the repo; it was added as `assets/diyseo-slogan.png` and then removed (still in git history at `cca3219`). The slogan is now drawn as SVG text instead (below).

**Design decisions (all owner-approved)**
- **Cover:** cream background (`#f6efd9`) with thin red stripes at the top and bottom, and no dark area. From top to bottom:
  - the medallion (1.9in);
  - the wordmark (3.6in);
  - the title "Website Owner's Guide" (Big Shoulders 900, 36pt, charcoal), centered vertically between the wordmark and the DIYSEO block;
  - the DIYSEO block: the wide logo and the slogan in one row (52px tall), with `941-500-3707 · DIYSEO.support@gmail.com` underneath.
  - No "Website by DIYSEO" and no footer.
- **Footer (every page except the cover)**, defined in the Playwright `footerTemplate` with images embedded as base64:
  - The page number ("x / N") is centered *above* the red line (Inter 600, `#446386`).
  - The red line is `2px solid #E63946`.
  - Below the line on the left: the DIYSEO wide logo (40px) and the slogan.
  - Below the line on the right, right-aligned: `941-500-3707 · DIYSEO.support@gmail.com` in Inter 600 (SemiBold), 10px, `#446386`, with an orange dot between the two.
  - No "Owner's Guide" label, no "Website by DIYSEO" and no website link.
- **Slogan:** the `slogan_svg(h)` function draws "No budget." / "No tech skills." / "No problem." as SVG text on fixed baselines (y = 13, 29, 45 in a 104×48 viewBox), in Inter 800. The colors are orange `#dc763a`, cog blue `#446386` and dark navy `#1c2d3d`. The owner asked several times for the lines to be perfectly level and evenly spaced. HTML text and the image both looked uneven, and SVG fixed it: measured at 600dpi, the gaps between lines were 84 and 83 px, with no tilt. **Don't switch it back to HTML text.**
- **Print color:** the footer template needs `-webkit-print-color-adjust:exact`, or the orange prints brownish.
- **DIYSEO brand:**
  - Colors: Cog Blue `#446386`, Dark Navy `#1c2d3d`, Cream `#f6efd9`, Orange `#dc763a`.
  - Fonts: Inter (installed locally), Google Sans and Roboto.
  - Roboto was tried for the contact line and then replaced by Inter 600 at the owner's request.
- **Owner guide wording rules:** the business pays for everything. Recommend only paid plans and never suggest free options, but don't mention in the guide who pays.

**Commits for this work** (branch `claude/wonderful-goldberg-4pk25d`, all pushed, not merged to `main`):
- `cca3219`
- `2953b75`
- `7cebc15`
- `58dbb40`
- `f793d19`
- `beb7c6c`
- `871ebb1`
- `2eea24e`

Each one changes a single thing, so any change can be undone with `git revert <hash>`.

**Status:** the full PDF was sent to the owner for review on December 5. Waiting for their feedback.

---

## Working rules (owner's standing requests)

- Work only on `claude/wonderful-goldberg-4pk25d`. Make one commit per change and push. Keep `main` (the live site) untouched. Don't merge or open a pull request unless asked.
- Keep every change easy to undo.
- Send one sharp screenshot for each change.
- Use the owner's images exactly, with no editing (or recreate them exactly when the owner allows it).
- Ask clarifying questions rather than guessing, and save credits.
- Skip the `mylife3737/cuddly-octo-barnacle` repo.
- Never put the owner's email or other private details into requests to outside services.

## Still open before go-live

- Set `repo:` in `admin/config.yml` after the repo transfer. Then create the GitHub OAuth app and add it in Netlify (see the manager login item above).
- Replace the `diyseosupport.github.io/7` links once the domain is bought.
- Real photos: placeholders currently show the file names from `images/`.
- The live ESPN schedule and scores feed hasn't been tested on the live site.
- After any change to page text in code, run `node tools/build_text.js`. It rebuilds `content/text/*.json`, keeps edits made at /admin, and lists any edit whose original text is gone. `assets/site-text.js` applies the wording and business info (`NAP0` holds the defaults written into the pages).
