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
- **Later (not yet): turn the owner's guide into a coded webpage.** Keep the current PDF look: lighter charcoal (#3B3839) cover with the medallion + wordmark (no red-background logo), site colors/fonts, table of contents, each section starting fresh. On the webpage use the **animated GIF logos for both** (Seven Grill `assets/logo-mark-flicker.gif` and the DIYSEO spinning-arrow `logo-small.gif` from Drive) and make the footer contact a real **hyperlink**. DIYSEO footer: logo, slogan in DIYSEO colors, 941-500-3707, DIYSEO.support@gmail.com. **No DIYSEO website link** (owner is changing it).

- Owner guide build: phone and email use Roboto (DIYSEO body font). Install it before building: `apt-get install -y fonts-roboto` (Inter is already installed).
