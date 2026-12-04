# PolySales logo: the Price Tag (handoff for Claude Code)

The product owner chose the **Price Tag** logo and the tagline **"Tag every sale"**. It replaces the P-ruler everywhere. This kit has the final files and the exact geometry. Your job is to put them in the app so that every place that shows the logo, the icons or the tagline uses the new one.

Design canvas (for reference only, not needed to build): https://claude.ai/code/artifact/188afe66-8a2e-42af-b8bd-515c5aad4d67#artboard-Price-Tag

Read `CLAUDE.md` and the project status file first, as usual. Keep everything the status file says is kept on purpose (storage keys, IndexedDB names, SQL names, `kaunta-*` ids, the Vercel URL).

## The design

- **Mark**: a P whose round part is a price tag (a pointed shape, not a curve), with an ember eyelet and an ember string. The P is ink on light backgrounds and white on dark ones. The eyelet and string are always ember (or all black on one-colour prints).
- **Wordmark**: "PolySales" in Manrope ExtraBold (800), tracking −0.025em. "Poly" is ink (white on dark) and **"Sales" is ember**. The kit has it outlined as paths, so no font is needed.
- **Tagline**: "Tag every sale" in Manrope Medium (500), tracking +0.01em, muted colour, under the wordmark. Sentence case, no full stop.
- **Small sizes**: below about 24 px the string is too thin to see, so leave it out and keep the P and eyelet (`favicon.svg` already does).

### Colours

| Token | Hex | Use |
|---|---|---|
| Ink | `#14161B` | P and "Poly" on light; icon backgrounds; the dark OG image |
| Ember | `#F25C1F` | eyelet, string, "Sales" |
| White | `#FFFFFF` | P and "Poly" on dark |
| Muted (light) | `#555B6A` | tagline on light |
| Muted (dark) | `#A6ABB8` | tagline on dark |
| Light ground | `#F2F3F5` | light OG image background |

Set `--k-logo-ink` and `--k-logo-ember` to these in both schemes: on Night, ink = `#FFFFFF`; on Day, ink = `#14161B`; ember = `#F25C1F` in both. Ember is only for the logo. Don't change the app's other colours.

### Mark geometry (drawn on a 120 grid)

```
stem:    <path d="M32 18V102"               stroke=INK   stroke-width=16  stroke-linecap=round  fill=none/>
tag:     <path d="M32 18H62L84 44L62 70H32" stroke=INK   stroke-width=16  stroke-linejoin=round fill=none/>
string:  <path d="M66 41Q84 18 102 14"      stroke=EMBER stroke-width=3.5 stroke-linecap=round  fill=none/>   (leave out below ~24 px)
eyelet:  <circle cx=63 cy=44 r=6 fill=EMBER/>
```

- Tight box, string included: `viewBox="23 9 82 102"` (ratio 0.804). Without the string: `viewBox="23 9 70 102"`.
- Centred in a 120 square: wrap it in `translate(-4 0)` (`svg/mark/mark-120-grid.svg`).

## Files in this kit

```
svg/mark/      mark.svg (ink + ember), mark-white.svg (white + ember), mark-black.svg, mark-white-mono.svg, mark-120-grid.svg
svg/lockup/    lockup-{horizontal|stacked}[-tagline]-{light|dark|black}.svg, wordmark-{light|dark}.svg
svg/icon/      app-icon.svg (rounded square), app-icon-maskable.svg (full bleed, mark inside the 80% safe zone),
               apple-touch-icon.svg (full bleed), favicon.svg (no string)
svg/og/        og-dark-1200x630.svg, og-light-1200x630.svg (stacked lockup with tagline)
png/           icon-192/512, icon-maskable-192/512, apple-touch-icon (180), favicon-16/32/48, favicon.ico (16+32+48),
               og-dark/light-1200x630, mark-1024, lockup @2x previews
lockup-ratios.json
source/build.py    the script that drew all of the above (Python, fontTools + HarfBuzz + rsvg-convert), as a reference
source/Logo.tsx.example
```

All text in the SVGs is outlined. Light lockups are for light backgrounds and dark lockups for dark ones; the lockups have transparent backgrounds.

Lockup sizes (width × height, for the `Lockup` component's ratios):

| Lockup | W × H |
|---|---|
| horizontal | 416.87 × 128 |
| horizontal-tagline | 416.87 × 128 |
| stacked | 312.83 × 246.08 |
| stacked-tagline | 312.83 × 275.92 |

## What to change in the repo

1. **`scripts/brand.mjs` stays the one source.** It draws every logo file into `public/` and `kaunta-handoff/design/logo/`. Change it to draw the Price Tag instead of the P-ruler: the new mark geometry above, "Sales" in ember, and the tagline "Tag every sale" outlined from Manrope Medium (it already outlines Manrope ExtraBold, so add the 500 weight). Keep its current output file names and sizes, so nothing that links to them changes. Then run it. Its output should match the files in this kit; use `source/build.py` and the kit files as the reference for spacing (mark-to-wordmark gap = 14/112 of the mark's height in the horizontal lockup; mark → wordmark baseline gap in the stacked one is in `build.py`).
   - If porting turns out to be slow, copy the kit files over the old ones under the existing names in `public/`, `public/brand/` and `kaunta-handoff/design/logo/` instead, and make `brand.mjs` match in a follow-up. Run `ls public public/brand` first and map each old file to its kit counterpart by role (icon, maskable, apple-touch, favicon, OG, lockups).
2. **`Logo` in `src/components/Icon.tsx`**: replace the P-ruler paths with the mark above, coloured with `--k-logo-ink` / `--k-logo-ember` (see `source/Logo.tsx.example`). Use the version without the string when it is drawn under 24 px (the counter top bar is the place to check).
3. **`Lockup`**: new ratios from the table above. The landing page's stacked lockup now has the tagline "Tag every sale"; the old tagline outlines go.
4. **Tagline as text** (anywhere it appears as words, not in a lockup: landing copy, `<meta name="description">`, Open Graph description, manifest `description`): "Tag every sale". Add it to the English and Kiswahili i18n files under one key. **Kiswahili:** keep the English text for now and add the translation to the status file's "Kiswahili strings need a native speaker's review" item. Don't invent one.
5. **Manifest and `index.html`**: point the icons at the new files (same names if `brand.mjs` keeps them). `theme_color` / `background_color` = `#14161B` if they are the app's night colour now, otherwise leave them. Add `<link rel="icon" href="/favicon.svg" type="image/svg+xml">` with the `.ico` as fallback if it isn't there yet. OG image: `og-dark-1200x630.png`.
6. **Service worker**: icons and brand files are precached, so new names must be in the precache list; the build normally takes care of this.
7. **Status file**: replace the "Logo, the P-ruler" notes under "Renamed PolySales" with a short "Logo: the Price Tag (2026-12-04)" section: what changed, the tagline, and where the files live.

## Checks

- `npm test` and `tsc` pass. Update any test that checks old logo paths, file names or lockup ratios.
- Look at the landing page, the counter (top bar and login), owner sign-in, `/super` sign-in and the admin header at 390 px and desktop, in both Night and Day: the mark is white on dark and ink on light, and the ember never sits on an ember background.
- Chrome's installability check is clean; the maskable icon looks right in a circle mask (Chrome DevTools → Application → Manifest → "Show only the minimum safe area").
- The favicon reads at 16 px in a browser tab, light and dark.
- `npm run test:e2e` if Playwright's browsers are installed (the status file says they weren't on the last machine).
- Commit when the owner asks; redeploy with `npx vercel deploy --prod` only when asked.
