# Seven Grill Sports Bar: Website Handover

**Date:** December 4, 2026
**Repository:** https://github.com/DIYSEOsupport/7 (public)
**Working branch:** `claude/wonderful-goldberg-4pk25d`
**Live branch:** `main`. Unchanged; still at commit `03b02e7` (October 27 site).
**Live site (expected):** https://diyseosupport.github.io/7/. GitHub Pages is on, but the address hasn't been opened to confirm it.

> Nothing from this session is live yet. All work is on the branch above, one commit per change, so any single change can be undone. To make it live, merge the branch into `main`. No pull request has been opened.

---

## 1. Business facts used on the site

| Item | Value |
|---|---|
| Name | Seven Grill Sports Bar |
| Address | 1100 El Jobean Rd Unit 128, Port Charlotte, FL 33948 |
| Phone | 941-979-8657 |
| Facebook | facebook.com/profile.php?id=61585700823777 |
| Hours (confirmed from Facebook, Dec 2026) | Sun–Thu 11 AM–9 PM, Fri–Sat 11 AM–10 PM. Matches `HOURS` in `index.html`. |
| Phone in `server_cheat_sheet.html` | (239) 560-3435. **Differs from 941-979-8657 used everywhere else. Confirm with the owner.** |

---

## 2. Complete file list

### Website

| File | Size | What it is |
|---|---|---|
| `index.html` | 68 KB | The whole website: one page with the menu, specials, games calendar, happy hour and visit info. The menu data is in a JavaScript list called `MENU`, about line 574. |
| `server_cheat_sheet.html` | 20 KB | "Server Playbook", a staff reference page. Renamed today from `03_server_cheat_sheet.html`. |

### Images used by the website (`assets/`)

| File | Dimensions | Where it's used |
|---|---|---|
| `assets/logo-mark.png` | 256 × 256 | Round brass medallion in the header (left of the lettering). Cut from `seven_grill_logo.png`, transparent background. |
| `assets/wordmark.webp` | 1540 × 615 | "SEVEN GRILL / SPORTS BAR" lettering in the header. From the owner's name-only image; the checkerboard drawn into it was made transparent, and the letters are unchanged. |
| `assets/logo-full.jpg` | 1148 × 928 | Whole logo image (medallion, lettering, red background). Used in the footer, the printable menu, the small "fan favorite" marks, and the link-preview image (`og:image`). |
| `assets/favicon.png` | 64 × 64 | Browser tab icon: the whole logo on a dark square. |
| `assets/apple-touch-icon.png` | 180 × 180 | Phone home-screen icon: the whole logo on a dark square. |

### Logo and brand source files

| File | Size | What it is |
|---|---|---|
| `seven_grill_logo.png` | 1.6 MB, 1148 × 928 | **Master logo.** The owner's sharpest version, with the Gemini ✦ watermark covered (the only edit). Earlier versions are in git history. |
| `seven_grill_logo_spec.md` | 8 KB | **Current logo spec** ("Cracked Crimson Edition"): exact colors, typography and a web guide. |
| `7logo.md` | 4 KB | Earlier, shorter logo spec. It describes a slate background, which is out of date. |
| `seven_grill_brand_voice.md` | 4 KB | Brand voice guide: tone, audience, phrases to use and avoid. |

### Menu and content

| File | Size | What it is |
|---|---|---|
| `menufront.jpeg` | 24 KB | Small photo of the printed food menu. |
| `barmenu.jpeg` | 12 KB | Small photo of the printed bar menu. |
| `seven_grill_menu_copy.md` | 12 KB | Menu descriptions and social post copy. |
| `seven_grill_website_blueprint.pdf` | 44 KB | Website plan (4 pages). Names no fonts. |
| `seven_sports_bar_grille_code.md` | 76 KB | Older version of the site code, kept for reference. It used the Oswald and Roboto Condensed fonts. |

### Project files

| File | What it is |
|---|---|
| `HANDOVER.md` | This document. |
| `README.md` | Short project overview and file guide (rewritten today). |
| `SESSION_UPDATES.md` | Older project log (March 2026). It lists about 20 marketing files in `/content/`, `/business/`, `/research/` and `/social_drafts/` that **are not in this repo**; a note at the top says so. |
| `LICENSE` | GNU GPL v3. |
| `.gitignore` | Keeps system and editor junk out of the repo (added today). Also excludes `images/`. |
| `images/` *(not in the repo)* | 10 owner photos and promo images. See section 7. |

### Removed today

| File | Why |
|---|---|
| `cd`, `k`, `python3` | Empty files left by mistyped commands. |
| `seven_grill_app.html` | A blank saved Pastebin page with no Seven Grill content. |
| `Gemini_Generated_Image_8puciu8puciu8puc.png` | Renamed to `seven_grill_logo.png`, then replaced with the sharper version. |

---

## 3. What was done this session (oldest first)

| Commit | Change |
|---|---|
| `59ca468` | Repo cleanup: removed stray files, renamed assets, new README and `.gitignore`. |
| `6a97826` → `7555e5b` | Logo replaced with the new brass medallion; rebuilt several times as better source images arrived. |
| `36effaa`, `6daccc9` | Tried recreating the name in a matching font (Bevan). **Replaced later**, because the owner wanted the real lettering image instead. |
| `54b672f` | Covered the Gemini ✦ watermark in the logo. |
| `98b59a3` | Whole logo image used everywhere the logo appears. |
| `ca55b03` | Big lettering added at the top of the page. **Moved into the header** in the next commit. |
| `797a74a` | Header redesign: medallion and lettering on the top row, nav tabs on a second row. |
| `3114015` | Lettering enlarged (124 px tall on desktop, 72 px on small screens). |
| `fb4779b` | Medallion and lettering centered in the header. |
| `a88f3a2` | Nav tabs centered under the lettering. |

### Current header layout

- **Row 1:** medallion (`logo-mark.png`, 104 px) and lettering (`wordmark.webp`, 124 px tall), centered. The light/dark toggle and **Call Now** button are on the right.
- **Row 2:** Menu · Happy Hour · Specials · Games · Visit, centered under the lettering.
- **Below the header:** the red scrolling ticker (today's special and happy hour).

---

## 4. Owner preferences learned (important)

- **Use the owner's images exactly as supplied.** Don't recreate, redraw or restyle the logo or lettering. The only accepted edit is removing the Gemini ✦ watermark. The medallion crop was asked for explicitly.
- **Send one sharp screenshot per change**, not several. Low-resolution screenshots looked "fuzzy" and caused confusion.
- **Keep everything reversible:** small commits on the branch, never straight to `main`, and no merge without asking.
- **The owner works from the Claude mobile app**, not a computer.
- **Ignore the old repo** `mylife3737/cuddly-octo-barnacle` (the owner said to skip it).

---

## 5. Open items and next steps

### Next up (owner's choice)

1. **Menu.** The website menu already matches the printed menu photos (starters, wings, nachos, salads, burgers, handhelds, sides, entrées, kids, bar). We need the owner to say what to change. The "New menu" and "Newmenu" photos (HEIC) in Google Drive may have updates. The "fan favorite" picks (`FAVS` in `index.html`) are **placeholders** until the owner confirms them.
2. **GIF logo.** We need the owner to say whether one exists or should be made, and where it goes. Drive has `giflogo.gif`, `logo-small.gif` and `The_new_dynamic_logo.gif`; `The_new_dynamic_logo.gif` and the `DIYSEO.gif` copies are the DIYSEO logo, not Seven Grill.

### Known issues

- **No phone layout.** `index.html` has no `<meta name="viewport">` tag and no `<!DOCTYPE html>`. Phones show a shrunken desktop page, even though the CSS already has phone styles. The fix was proposed but **not applied**: the owner stopped it to work on the header first.
- **Phone number in the Server Playbook** (`server_cheat_sheet.html`) differs from the rest of the site (see section 1).
- **The hero photo is still a placeholder** ("Photo: the bar & TVs"). It needs a real photo.
- **The live site address is unverified** (blocked from this environment).

### Placeholders still unknown (from `SESSION_UPDATES.md`)

Happy hour start and end times · story behind the name · owner names · opening date · Instagram and TikTok handles.

---

## 6. Google Drive files checked (for reference)

| Drive file | What it is |
|---|---|
| `IMG_0906.jpg` | Marked-up logo comparison sheet (the medallion design was checked). |
| `The_new_static_logo.png`, `DIYSEO.gif`, `DIYSEO.jpg` | DIYSEO logo, not Seven Grill. |
| `logo decal.PNG` | Political campaign sign, unrelated. |
| `IMG_1424.png`, `IMG_1425.png` | Phone screenshots, unrelated. |
| `New menu`, `Newmenu` (HEIC, shared by another account) | Possibly new menu photos. Not opened yet. |

---

## 7. Owner photos and promo images (`images/`, not in the repo)

These were saved December 4 and renamed to describe each picture. When the site is updated, **use labeled placeholders that show the image file name** (for example "Photo: burger-sweet-potato-fries.jpg") wherever a photo belongs. Not every image will be used.

> **`images/` is listed in `.gitignore`**, at the owner's request. Files there are **not saved to GitHub** and disappear when the cloud session ends. Confirm with the owner whether to keep them out or commit them.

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

### Facts found in these images

- **Happy hour:** Monday–Sunday, 2–6 PM. $1 off drafts, $1 off wells, $3 off buckets. This fills the `[HAPPY HOUR START]` / `[HAPPY HOUR END]` placeholders.
- **Weekly specials:** Tuesday Nachos $9.99 · Wednesday Burger Day $9.99 · Thursday Quesadilla Day $9.99 (dine-in only). Check these against `SPECIALS` in `index.html` during the menu update.
- **Social handle:** @SevenGrillSportsBar (on the happy hour promo).
- **Email:** SevenGrillPortCharlotte@gmail.com (on the nachos promo).
- **Phone:** 941-979-8657 on every promo, which supports it over the (239) number in the Server Playbook.
- **Original logo:** a simple line-art version (circle, crossed knife and fork, flame, "Seven GRILL Sports Bar") appears on the glassware and flyer. It's different from the brass medallion and is likely the faint logo on the printed menus.

---

## 8. Notes for the next handover

- **Create instructions for new clients to take over the site after completion.** For example: how to edit hours, menu items, prices and specials; how to swap photos; how changes go live on GitHub Pages; and who to contact for help. *(Requested by the owner, December 4.)*
- **Ask clarifying questions throughout** rather than guessing (owner's standing request).
- **Save credits:** don't process or optimize the `images/` files until they're actually placed on the site.
