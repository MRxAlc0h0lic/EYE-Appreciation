# EYE – Personal Appreciation Experience

14 personal appreciation pages for members of **EYE – Egyptian Youth (المصريون الشباب)**, each with a message from **Eng. Youssif Ahmed Ali Zayed** in Egyptian Arabic, plus 2 standalone English gifts (`fahd.html`, `maryam-sayed.html`) for OR leadership.

## What's inside

```
EYE_Appreciation/
  index.html            ← Organizer dashboard (for you only)
  pages/                ← One independent page per member (14 generated) + 2 standalone gifts (16 files)
  assets/fonts/         ← Cairo Arabic font (offline) + its OFL license
  build/                ← Source: letters.py (all messages) + generate.py
  README.md
```

Every page has an opening screen with the member's name, an **Open Your Message** button, the personal letter (shown with confetti), an exam-encouragement section, a "Freeze → stronger return" closing section, the signature, a **Back to the Beginning** button and the EYE footer.

## Run locally

No install and no internet needed. Unzip the folder and double-click `index.html`, or any file inside `pages/`.
Keep the folder structure as it is so the pages can find the Cairo font. If a page is opened on its own, outside the folder, it still works but falls back to the device's Arabic font.

## Send to members

The dashboard is for the organizer. Each member should get **only their own link**.

**Option A – free hosting (recommended)**
1. Go to https://app.netlify.com/drop and drag in the whole `EYE_Appreciation` folder. GitHub Pages or Cloudflare Pages work too.
2. Open the site's `index.html` and use **نسخ الرابط** (Copy Link) on each card to copy that member's own link.
3. Send each link privately (WhatsApp, etc.).

Pages are marked `noindex`, so search engines won't list them. The dashboard is not password-protected, though. If you'd rather members not find it, delete `index.html` from the uploaded copy after copying the links.

**Option B – send files directly:** send each member their HTML file from `pages/`. It opens in any phone browser.

## Add the official EYE logo

Put the official logo at `assets/logo.png`. It appears automatically on every page. Until then, a text "EYE" wordmark is shown, and no logo has been invented.

## Edit a message or a name

1. Edit `build/letters.py`. Each member has `ar` (Arabic name), `en`, `g` (`f`/`m` for gendered Arabic), `title`, `paras`, `exam` and `closing`.
2. Run `python3 build/generate.py` to rebuild every page and the dashboard.

> ⚠️ Check the Arabic spelling of **Rodai Neamat** (currently `روضي نعمات`). It was written from the English spelling only.

## Tech

Pure HTML, CSS and vanilla JavaScript. No backend, no external requests, Arabic RTL, mobile-first. Animations turn off automatically for users with "reduce motion" enabled.
