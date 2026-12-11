# Fajr (فجر): digital menu demo

A mobile-first QR menu for a **fictional** specialty café in Riyadh. Portfolio demo with sample content. Fajr is not a real business.

Plain HTML, CSS and vanilla JS. No framework, no build step, no backend.

## Files

| File | What it is |
|---|---|
| `menu.json` | **All content**: café info, hours, categories, items, prices, calories, allergens, photos. The only file you edit day to day. |
| `index.html` | Page shell. |
| `styles.css` | All styling (light and dark, RTL and LTR). |
| `app.js` | Renders the menu from `menu.json`; language toggle, search, chips, expand. |
| `images/` | The 5 photos (WebP). |
| `netlify.toml` | Netlify settings (no build; `menu.json` is never cached stale). |

## Editing the menu

Change `menu.json` and redeploy. Nothing else needs touching.

- **Price or calories:** change `price` / `calories` (numbers, no quotes).
- **Sold out today:** set `"available": false`. The item greys out with "نفد اليوم".
- **New / iced / hot tags:** `"tags": ["new", "iced"]`. Any of `new`, `iced`, `hot`.
- **Allergens:** any of `milk`, `nuts`, `gluten`, `eggs`. Empty list shows "contains none of these".
- **Choices** (e.g. the bean for Iced V60): add an `options` object like the one on `iced-v60`.
- **Photo cards ("Fajr picks"):** any item with `"signature": true` and an `image` path appears in the photo row, in menu order.
- **Hours:** `hours.default` applies every day; add a day key (`sun`, `mon`, `tue`, `wed`, `thu`, `fri`, `sat`) to override it. Closing after midnight works (`"close": "01:00"`). "Open now" is computed in Riyadh time (`timezone`), whatever time zone the customer's phone is set to.
- **Footer links:** fill `maps_url`, `whatsapp` (number with country code, e.g. `9665XXXXXXXX`) and `instagram` (handle or URL). An empty value hides its button.

Validate the JSON before deploying (a missing comma breaks the whole menu): paste it into any JSON validator, or run `python3 -m json.tool menu.json`.

## Swapping the photos

The photos now in `images/` are **low-resolution interim placeholders** (200 to 512 px). Replace them with full-size versions under the same file names:

| File | Shown | Export at | Target size |
|---|---|---|---|
| `hero.webp` | Top of page | 1280 × 720 | ≤ 70 KB |
| `date-cardamom-latte.webp`, `strawberry-cloud-matcha.webp`, `saffron-cream-latte.webp`, `pistachio-kunafa-cheesecake.webp` | Photo cards | 600 × 600 (square) | ≤ 50 KB each |

Convert with e.g. `cwebp -q 78 -resize 600 600 in.jpg -o out.webp`, or squoosh.app.

Why 50 KB and not 80: fonts + code are about 190 KB, and all 4 card photos load on the first screen. At 80 KB each the page lands near 590 KB, over the 500 KB budget.

## Running locally

`fetch()` needs a web server (opening `index.html` as a file won't load `menu.json`):

```bash
cd fajr-menu
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploying to Netlify

Drag the `fajr-menu` folder onto https://app.netlify.com/drop, or connect the repo and set **Base directory** to `fajr-menu` (no build command).

## Measured (local, Lighthouse 12 mobile preset)

| | Performance | Accessibility | Best practices | SEO | Page weight |
|---|---|---|---|---|---|
| Placeholder photos | 100 | 100 | 100 | 100 | 228 KiB |
| Full-size photos (~45 KB each) | 98 | | | | 416 KiB |

Measured against a local server, so real-world numbers on Netlify and a phone network will differ somewhat. Re-run Lighthouse after deploying.

## Accessibility notes

- The plan's accent `#D9622B` on the sand background is 3.15:1, below WCAG AA (4.5:1) for small text such as prices. It is kept as the brand fill (active chip, "new" tag, with dark text at 4.96:1); prices use a deeper `#A84A18` (4.94:1) in light mode. Dark mode uses `#D9622B` for prices directly (4.96:1).
- Items are real buttons with `aria-expanded`; one open at a time.
- Arabic search ignores diacritics and folds أ/إ/آ → ا, ة → ه, ى → ي, so "اسبريسو" finds "إسبريسو".
