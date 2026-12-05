# Seven Grill Sports Bar: Website Owner's Guide

This guide is for the owner of Seven Grill Sports Bar. You don't need to know any code. It covers:

1. What you're getting
2. The accounts you'll own
3. Putting the site online with Netlify
4. Netlify's free plan: what to watch
5. Making everyday updates
6. Fixing a mistake
7. Getting your own domain (web address)
8. Connecting your domain to the site
9. Business email on your domain
10. Google Business Profile
11. After your domain is live: final touches
12. What updates itself
13. Handover checklist
14. Getting help

> **Screens change.** Netlify, GitHub and the domain companies update their websites often. If a button has a slightly different name than this guide says, look for the closest match. The steps stay the same.

---

## 1. What you're getting

Your website is a small set of files. Nothing needs to be installed and there's no monthly software to pay for.

| Page or file | What it is |
|---|---|
| **Home page** (`index.html`) | Menu, Happy Hour, weekly specials, Game Day Specials, the Specials / Game Days calendar, hours and directions. |
| **Schedule page** (`schedule.html`) | Every NFL, NBA and MLB game for today and the next 7 days, with times, TV channels and live scores. |
| **Server Playbook** (`server_cheat_sheet.html`) | One-page staff sheet. Print it, laminate it, post it at the server station. |
| **PDFs** (`pdf/` folder) | `seven-grill-menu.pdf` (printable menu) and `server-playbook.pdf`. The links inside them are clickable. |
| **Logo files** (`assets/` folder) | Logo images, including the flickering-flame GIFs. Use these anywhere (Facebook, flyers, email). |
| **Photos** (`images/` folder) | Your food and promo photos, ready to be placed on the site. |

**Your logo files** (in `assets/`):

- `logo-mark-flicker.gif`: round medallion with the flame flickering (used in the website header and footer)
- `logo-lockup-flicker.gif`: medallion plus the SEVEN GRILL / SPORTS BAR lettering, see-through background
- `logo-full-flicker.gif`: your full original logo image with the red background, flame flickering
- `logo-mark.png`, `wordmark.webp`, `logo-full.jpg`: still versions

---

## 2. The accounts you'll own

Everything below should be **in your name, with your email**, so you always control your website. Save every username and password in one safe place (a password manager, or a notebook kept at the office).

| Account | What it does | Cost |
|---|---|---|
| **GitHub** ([github.com](https://github.com)) | Stores your website files and keeps a history of every change. | Free |
| **Netlify** ([netlify.com](https://www.netlify.com)) | Puts your website on the internet and republishes it each time you make a change. | Free plan (see section 4) |
| **Domain registrar** | Where you buy your web address, like sevengrillsportsbar.com. | About $10–$20 a year for a .com |
| **Email provider** (optional) | Email on your domain, like info@sevengrillsportsbar.com. | Free (forwarding) to a few dollars a month per mailbox |
| **Google Business Profile** ([business.google.com](https://business.google.com)) | Your listing on Google Search and Maps. | Free |

**Tip:** use the bar's main email, **SevenGrillPortCharlotte@gmail.com**, for all of these accounts, and turn on two-step verification wherever it's offered.

---

## 3. Putting the site online with Netlify

Your web person will do most of this with you on delivery day. It takes about 15 minutes.

### Step 1: Get the website files into your GitHub account

1. Go to [github.com](https://github.com) and click **Sign up**. Use the bar's email.
2. Send your GitHub username to your web person.
3. Your web person **transfers** the website to your account. You'll get an email from GitHub; open it and click **Accept**.
4. You'll now see a project in your GitHub account holding all the website files.

### Step 2: Create your Netlify account

1. Go to [netlify.com](https://www.netlify.com) and click **Sign up**.
2. Choose **Sign up with GitHub** and approve the request. This links the two accounts.
3. Pick the **Free** plan.

### Step 3: Connect the website to Netlify

1. In Netlify, click **Add new project** (it may say **Add new site**), then **Import an existing project**.
2. Choose **GitHub**, and allow Netlify to see your website project.
3. Pick the Seven Grill website project from the list.
4. Fill in the settings:
   - **Branch to deploy:** `main`
   - **Build command:** leave it **empty**
   - **Publish directory:** leave it empty (or type a single period: `.`)
5. Click **Deploy**. In about a minute your site is live at an address like `random-name-123.netlify.app`.

### Step 4: Give it a nicer Netlify name

1. In your site's settings, find **Change project name** (or **Change site name**).
2. Type something like `sevengrill`. Your temporary address becomes **sevengrill.netlify.app** (if the name is free).

From now on, **every change saved in GitHub is published by Netlify automatically**, usually within a minute.

---

## 4. Netlify's free plan: what to watch

Netlify's Free plan gives you a monthly allowance of **credits**. Visitors and updates both use credits. The numbers below are from [Netlify's pricing page](https://www.netlify.com/pricing/) and [how credits work](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/); check those pages for current figures.

| | Uses |
|---|---|
| Monthly allowance (Free plan) | **300 credits** |
| Each time you publish a change | **15 credits** |
| Each GB of visitor traffic | **20 credits** |
| Rolling back to an earlier version | Free |

**What that means for you:**

- A first visit to your site downloads a little under 1 MB, so the free plan comfortably covers **thousands of visitors a month** plus a few updates.
- **Group your changes.** Make all of the week's edits at once instead of saving ten small edits separately: each save is a publish, and each publish costs 15 credits.
- If you run out, Netlify **pauses** the site until next month, and visitors see "Site not available." It never charges you on the Free plan.
- Check your usage now and then: Netlify, then **Team** (or **Billing**), then **Usage**.
- If the bar gets busy online, Netlify's **Personal** plan (about $9 a month) gives you more credits and lets you buy extra so the site never pauses.

---

## 5. Making everyday updates

You'll do all of this in your web browser on GitHub, on a phone or a computer. A computer is easier for longer edits.

### How to edit, every time

1. Sign in at [github.com](https://github.com) and open your website project.
2. Tap the file you need, usually **`index.html`**.
3. Tap the **pencil** icon (**Edit this file**).
4. Find the text you want to change:
   - **Computer:** click inside the editor and press **Ctrl+F** (**Cmd+F** on a Mac), then type a word from the text.
   - **Phone:** use your browser's **Find in page**, or scroll.
5. Change **only** the words or numbers. Leave the quote marks `"`, commas `,` and brackets `[ ] { }` exactly where they are.
6. Tap **Commit changes**, type a short note like "Changed Friday hours", and tap **Commit changes** again.
7. Wait about a minute, then refresh your website to check.

> **Golden rule:** change what's **inside** the quote marks, never the marks themselves. If something looks wrong after saving, see section 6. You can always go back.

### Opening hours

Search for `var HOURS`. You'll see:

```
var HOURS = {0:[11,21],1:[11,21],2:[11,21],3:[11,21],4:[11,21],5:[11,22],6:[11,22]};
```

- The first number in each group is the **day**: `0` = Sunday, `1` = Monday, through `6` = Saturday.
- Inside the brackets are **opening and closing hours on a 24-hour clock**: `11` = 11 AM, `21` = 9 PM, `22` = 10 PM.
- Example: to close at 11 PM on Saturday, change `6:[11,22]` to `6:[11,23]`.

The site's "Open now / Closed" sign and the calendar use these hours automatically. Also update your hours on Google (section 10), Facebook and the Server Playbook so they all match.

### Weekly specials (Tuesday to Thursday)

Search for `var SPECIALS`:

```
2:{t:"Nacho Tuesday",price:"$9.99 nachos",d:"Nachos on tortilla or house chips, ..."},
```

- `t:` is the name, `price:` is the price line, `d:` is the description.
- `2` = Tuesday, `3` = Wednesday, `4` = Thursday.
- Change the words inside the quote marks.

Further down, search for `$9.99 Nachos`, `$9.99 Burgers` and `$9.99 Quesadilla`. These are the short calendar versions; update them to match.

### Game Day Specials

Search for `var FOOTBALL`. Each item looks like this:

```
{n:"Wings",p:"90¢",d:""}
```

`n:` is the name, `p:` the price, `d:` an optional description. Change prices or names inside the quotes.

Then search for `During every game:` and update the short calendar line to match.

### Happy Hour

- **Days and time:** search for `Happy Hour</span>`. Change `2–6 PM` and `Mon – Sun`.
- **Deals:** just below, change `$1` / `off drafts` and the next lines.
- **Top banner:** search for `Today 2–6 PM` and update it too.
- **Changing the time** (not just the deals) also needs one small change in the code that shows "Happy Hour live now". Ask your web person for that part.

### Menu prices and items

Search for the item's name, for example `Pub Pretzels`:

```
["Pub Pretzels",14,"3 pretzels, served with beer cheese."],
```

The number is the price: change `14` to `15` for $15. The text after it is the description. **Don't** add a `$` sign to the number.

To **add** a new item, copy an existing line from the same section, paste it right below, and change the name, price and description. Each line ends with a comma.

To **remove** an item, delete its whole line, from `[` to `],`.

> **After menu changes, update the PDF menu too.** See "Updating the PDFs" below.

### Phone number

The phone number appears in several places. Search for `941-979-8657` **and** `19419798657` (the tap-to-call version) and change every match, in `index.html`, `schedule.html` and `server_cheat_sheet.html`.

### One-time events (like Bike Night)

One-time events are written a little differently. For a new event, send your web person the flyer, date, time and details. Old events hide themselves from the Specials section once the date has passed.

### Photos

Your photos are in the `images/` folder, and the website shows grey boxes labeled with each photo's file name (for example `promo-nachos-tuesday.jpg`). To add or replace photos:

- **Easiest:** send the photos to your web person.
- **Do it yourself:** in GitHub, open the `images` folder, tap **Add file**, then **Upload files**. Use the **exact same file name** as the box on the website so the right spot can be filled in. Your web person can then switch the box to show the photo.

### Updating the PDFs

The PDF menu and Playbook don't change by themselves when you edit the website. After menu changes:

1. Open your website, go to the **Menu**, and tap **View paper menu**.
2. Tap **Print**, choose **Save as PDF**, and name it `seven-grill-menu.pdf`.
3. In GitHub, open the `pdf` folder, tap **Add file**, then **Upload files**, upload it, and **Commit changes**. It replaces the old one.

The links inside the PDF still work when you save it this way. For the Server Playbook, open `server_cheat_sheet.html` on your website and do the same, naming the file `server-playbook.pdf`.

---

## 6. Fixing a mistake

Nothing you do here is permanent. Two ways to undo:

**Quickest: roll back in Netlify (free, about 30 seconds)**

1. In Netlify, open your site and go to **Deploys**.
2. Tap the last version that looked right (the list shows dates and your commit notes).
3. Tap **Publish deploy**. Your site goes back to that version right away.
4. Then fix the file in GitHub, or ask your web person.

**In GitHub:** every file has a **History** button showing each change and who made it. Your web person can restore any earlier version.

---

## 7. Getting your own domain (web address)

### Pick a name

- Short, easy to say, easy to spell: for example **sevengrillsportsbar.com** or **sevengrillpc.com**.
- Get a **.com** if you can. It's what customers type by habit.
- Avoid hyphens and odd spellings.

### Where to buy

Any of these work; prices for a .com are usually about $10–$20 a year. Compare the **renewal** price, not just the first-year deal.

- **Netlify** itself. **Easiest**, because it connects automatically with no settings to type. Buy it under **Domains** in Netlify.
- **Cloudflare** ([cloudflare.com](https://www.cloudflare.com/products/registrar/)): sells domains at cost.
- **Porkbun** ([porkbun.com](https://porkbun.com)) or **Namecheap** ([namecheap.com](https://www.namecheap.com)): low prices, simple.
- **Squarespace Domains** ([domains.squarespace.com](https://domains.squarespace.com)): the former Google Domains.

### When you buy

- Register it **in the bar's name, with your email**. This proves you own it.
- Turn on **auto-renew**. If a domain expires, someone else can buy it.
- Turn on **privacy protection** (usually free) so your home address isn't public.
- Skip the extras the checkout offers (website builders, hosting, "SEO" packages). You don't need them.

---

## 8. Connecting your domain to the site

**If you bought the domain from Netlify,** it's connected automatically. Skip to "Make it secure" below.

**If you bought it somewhere else:**

1. In Netlify, open your site, then **Domain management**, then **Add a domain**. Type your domain (for example `sevengrillsportsbar.com`) and confirm.
2. Netlify asks how to connect it. Pick **one** option.

**Option A (recommended): let Netlify handle it ("Netlify DNS")**

1. Choose **Set up Netlify DNS**. Netlify shows you **four "name servers"**: addresses that look like `dns1.p01.nsone.net`.
2. Sign in where you bought the domain, find **Nameservers** (sometimes under **DNS** or **Manage domain**), choose **Custom nameservers**, and paste in Netlify's four.
3. Save. It can take a few hours, occasionally up to 48, to take effect.

**Option B: keep the settings where you bought it**

At your domain company, find **DNS records** and add these two (Netlify's screen shows the exact values for your site; use those if they differ):

| Type | Name / Host | Value / Points to |
|---|---|---|
| A | `@` | `75.2.60.5` |
| CNAME | `www` | `sevengrill.netlify.app` (your Netlify address) |

- If there's already an **A** or **AAAA** record for `@` or `www`, delete it.
- Netlify recommends making the **www** version your main address when you use Option B.

See [Netlify: configure external DNS](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/) for details.

**Make it secure (the padlock)**

Netlify adds a free security certificate (HTTPS) automatically once your domain is connected. In **Domain management**, under **HTTPS**, wait for it to say the certificate is active. This can take up to a day. If it's still not active after that, click **Verify DNS configuration**.

---

## 9. Business email on your domain

Customers trust **info@sevengrillsportsbar.com** more than a Gmail address. There are three ways to do it:

| Option | What you get | Cost |
|---|---|---|
| **Email forwarding** | Mail sent to info@yourdomain arrives in your existing Gmail. Simplest. | Free with many domain companies, or [Cloudflare Email Routing](https://www.cloudflare.com/developer-platform/products/email-routing/) |
| **Google Workspace** ([workspace.google.com](https://workspace.google.com)) | Real mailboxes that work just like Gmail, plus Calendar and Drive. | A few dollars a month per person |
| **Microsoft 365** ([microsoft.com](https://www.microsoft.com/microsoft-365/business)) | Outlook mailboxes plus Word and Excel. | A few dollars a month per person |

**Setting it up (any provider):**

1. Sign up and enter your domain.
2. The provider gives you a few records to add (usually **MX** records plus one **TXT** record).
3. Add them **wherever your domain's settings live**:
   - Option A in section 8: in **Netlify**, under **Domains**, your domain, then **DNS settings**, then **Add new record**.
   - Option B: at the company where you bought the domain.
4. Wait for the provider to confirm. That usually takes minutes to a few hours.

> **Important:** if you switch to Netlify DNS (Option A) after setting up email, re-add the email records in Netlify, or email will stop arriving.

---

## 10. Google Business Profile

This is what people see when they search "Seven Grill" or "sports bar near me" on Google and Maps. It matters more than almost anything else for a local bar.

1. Go to [business.google.com](https://business.google.com) and sign in with the bar's Google account.
2. Search for **Seven Grill Sports Bar**. If it already exists, **claim** it; otherwise **add** it.
3. **Verify** it. Google may ask for a video of the bar, a phone call, or a postcard.
4. Fill in **everything**:
   - **Website:** your new domain (or the Netlify address until you have one)
   - **Hours:** exactly the same as on the website
   - **Phone:** 941-979-8657
   - **Menu:** link to your website menu, for example `yourdomain.com/#menu`
   - **Categories:** "Sports bar" first, then "Bar & grill"
   - **Photos:** food, drinks, the bar, the TVs, the outside sign
5. **Post your specials** (Nacho Tuesday, Game Day Specials, events) as Google **Posts** each week.
6. **Reply to reviews**, good and bad, kindly and quickly.
7. Get your **review link**: on your profile, choose **Ask for reviews** to get a short link. Put it on the Google review cards your servers hand out (the Playbook says to ask at every check drop). A QR code of this link on each table works great.

Also add your website address to your **Facebook page**.

---

## 11. After your domain is live: final touches

A few links still point to the old test address (**diyseosupport.github.io/7**). Your web person will update them, or you can:

1. In GitHub, open each of these files: `index.html`, `schedule.html`, `server_cheat_sheet.html`.
2. Search for `diyseosupport.github.io/7` and replace each one with your domain, for example `sevengrillsportsbar.com`.
3. Re-save both PDFs (section 5, "Updating the PDFs") so their links use the new address.
4. Ask your web person to turn off the old test site.

---

## 12. What updates itself

You never need to touch these:

- **Game schedule, TV channels and live scores** on the Schedule page, the red banner at the top, and the calendar's **Game Days** view. They come from ESPN's free public sports data. If ESPN ever changes it, the site shows "couldn't load" with your phone number instead of breaking; tell your web person.
- **"Open now / Closed"** and **today's special** in the banner, from your hours and specials.
- **Bike Night and other one-time events** disappear from the Specials section after their date.

---

## 13. Handover checklist

- [ ] GitHub account created and website transferred to it
- [ ] Netlify account created, site connected, name set (sevengrill.netlify.app)
- [ ] Site checked on a phone and a computer
- [ ] Domain bought in the bar's name, auto-renew on
- [ ] Domain connected and the padlock (HTTPS) is active
- [ ] Business email working (if wanted)
- [ ] Google Business Profile verified, with website, hours and menu link
- [ ] Facebook page links to the website
- [ ] Old test links replaced and PDFs re-saved
- [ ] Usernames and passwords saved somewhere safe
- [ ] Server Playbook printed and posted

---

## 14. Getting help

**Your web support:** [WEB SUPPORT NAME, PHONE AND EMAIL]

When you ask for help, it's quickest to send:

- what you were trying to change,
- a screenshot of what you see,
- the time you made the change (so it's easy to find in Netlify's **Deploys** list).
