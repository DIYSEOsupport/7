# Seven Grill Sports Bar

Website and marketing materials for **Seven Grill Sports Bar**, an independently owned sports bar and grill in Port Charlotte, FL.

## Website

| File | What it is |
|---|---|
| `index.html` | The main website. It loads its menu and specials from `content/`, so view it through the live site or a local web server (`python3 -m http.server`), not by double-clicking the file. |
| `server_cheat_sheet.html` | Server Playbook, a quick reference for staff |
| `admin/` | Manager login at `/admin` (Sveltia CMS). Managers sign in with GitHub and edit hours, Happy Hour, specials, Game Day, events, the menu, photos, business info and all page wording. Saves are drafts with a Netlify deploy preview until published. Settings in `admin/config.yml`; setup steps in `OWNER_GUIDE.md` section 3, Step 5 |
| `content/` | The site's editable content as JSON (`hours`, `happy-hour`, `specials`, `events`, `menu`, `photos`). The pages read these on load; `/admin` saves to them |
| `content/business.json`, `content/text/` | Business info (name, address, phone, Facebook) and every other piece of page wording, applied by `assets/site-text.js`. Empty or missing = the original wording in the page. After changing page text in code, run `node tools/build_text.js` to refresh the wording lists (edits are kept) |
| `schedule.html` | Game Schedule page (Schedule tab): NFL, NBA and MLB games for today + 7 days, live from ESPN's free public feed (no key) |

## Brand and content

| File | What it is |
|---|---|
| `seven_grill_brand_voice.md` | Brand voice guide: tone, audience, key messages |
| `seven_grill_menu_current.md` | Current menu as text, from the owner's photos, plus specials and happy hour |
| `seven_grill_menu_copy.md` | Menu descriptions |
| `images/` | Owner photos, promo images and menu photos (see `NOTES_NEXT_HANDOVER.md`) |
| `NOTES_NEXT_HANDOVER.md` | Notes saved for the next handover |
| `seven_grill_logo_spec.md` | Exact logo spec: colors, typography, web guide (current) |
| `7logo.md` | Earlier, shorter logo spec |
| `seven_grill_logo.png` | Original full-size logo (made in Gemini) |
| `assets/` | Website copies of the logo: full image, tab icon, home-screen icon, and `logo-mark-flicker.gif` (header medallion with the flame flickering) |
| `OWNER_GUIDE.md` | Website owner's guide: Netlify hosting, everyday updates, domain, business email, Google Business Profile. PDF copy in `pdf/owner-guide.pdf` (rebuild with `python3 tools/make_owner_guide.py`) |
| `pdf/` | `seven-grill-menu.pdf`, `server-playbook.pdf` and `owner-guide.pdf`, with clickable links (website, specials, schedule, call, directions, Facebook). Rebuild with `node tools/make_pdfs.js` after menu changes |
| `tools/make_flame_gif.py` | Rebuilds the flame GIFs from the exact logo images (only the flame moves): `assets/logo-mark-flicker.gif` (medallion, used in header), `assets/logo-lockup-flicker.gif` (medallion + lettering, transparent), `assets/logo-full-flicker.gif` (whole original image) |
| `menufront.jpeg`, `barmenu.jpeg` | Photos of the printed food and bar menus |
| `seven_grill_website_blueprint.pdf` | Website plan |
| `seven_sports_bar_grille_code.md` | Earlier version of the site code (kept for reference) |
| `HANDOVER.md` | Detailed handover: files, changes, open items |
| `SESSION_UPDATES.md` | Project log, confirmed facts and open placeholders |

## Quick facts

- **Hours:** 11 AM – 9 PM, 7 days a week
- **Price range:** $10–20 per person
- **Seating:** 130 seats plus a private room (~10)
- **Screens:** 10 large-screen TVs

## License

See `LICENSE`.
