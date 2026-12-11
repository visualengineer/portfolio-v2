# Website edit checklist

Line numbers refer to the source at the time of review and may move as edits are made.

| # | Status | Page URL | Source file and line | Edit |
|---|---|---|---|---|
| 2 | Done | [City Spare Space](https://jamesgarnham.com/work/city-spare-space/) | `dist/work/city-spare-space/index.html:111` | ~~Story slide. Remove the source with `srcset="x"` and remove the `media` attribute from the remaining source. Keep the fallback image.~~ |
| 3 | Done | [City Spare Space](https://jamesgarnham.com/work/city-spare-space/) | `dist/work/city-spare-space/index.html:120` | ~~Market slide. Remove the source with `srcset="x"` and remove the `media` attribute from the remaining source. Keep the fallback image.~~ |
| 5 | Done | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:61` | ~~The 320w and 640w hero files are missing. Keep the working `src` and remove `srcset` and `sizes` for now. When smaller variants are available, restore both attributes using the actual image widths and a fallback size.~~ |
| 6 | Done | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:114` | ~~Style guide. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image.~~ |
| 7 | Done | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:120` | ~~Grid and mobile panels. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image.~~ |
| 8 | Done | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:126` | ~~Inner page header. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image.~~ |
| 9 | Done | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:132` | ~~People panel. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image.~~ |
| 13 | To do | [Homepage](https://jamesgarnham.com/) | `dist/index.html:5` | Set the viewport content to `width=device-width, initial-scale=1` so the page no longer sets a maximum zoom level. |
| 15 | To do | [Homepage](https://jamesgarnham.com/) | `dist/index.html:170` | Style homepage archive link and section at bottom. |
| 17 | Deferred | [Trinity London](https://jamesgarnham.com/work/trinity-london/) | `dist/work/trinity-london/index.html:68` | Use a paragraph for the case-study introduction. Preserve its existing typography with a scoped style if needed. |
| 25 | Deferred | [Homepage](https://jamesgarnham.com/) and [sandbox test page](https://jamesgarnham.com/sandbox/index-test.html) | `scss/home.scss:325` and `scss/sandbox/home-test.scss:483` | If keeping the test homepage, move the identical `.logo-strip` styles into one Sass partial and use it in both entry points. |
| 29 | To do | [Logos — OCD tile](https://jamesgarnham.com/work/logos/#ocd) | `dist/work/logos/index.html:267` | OCD moved here from the archive. Replace the tile’s Lorem ipsum overlay with the project introduction. |
| 36 | Deferred | [Co:mix](https://jamesgarnham.com/work/co-mix/) | `dist/work/co-mix/index.html:67`, `dist/work/co-mix/index.html:76`, and `dist/work/co-mix/index.html:86` | Replace the placeholder intro and copied Istesso content with Co:mix copy and artwork. Keep the existing brand guidelines image. |
| 38 | To decide | [About](https://jamesgarnham.com/about.html) | `dist/about.html:94`, `dist/about.html:97`, and `dist/about.html:118` | Either add a one-page CV PDF as a separate option or combine the CV links into a single option using the 2026 CV with references. All three links currently open the same PDF. |
| 47 | To review | [Traffic Matters](https://jamesgarnham.com/work/traffic-matters/) | `dist/work/traffic-matters/index.html:148` and seven subsequent image sources | Change `img/clients//traffic-matters/` to `img/clients/traffic-matters/` in the eight active image sources. Keep the existing filenames and breakpoints. |
| 48 | To review | [Homepage](https://jamesgarnham.com/) | `dist/index.html:50` | Consider changing the H1 to “Freelance UI/UX Design Engineer in London” to match the homepage title. |
| 49 | To review | [Homepage](https://jamesgarnham.com/) | `dist/index.html:51` | Consider using a paragraph for the supporting intro, with matching `<p>` and `</p>` tags. The current `<h2>` and `</h2>` tags already match. |
| 50 | Deferred | [Sarasin Partners](https://jamesgarnham.com/work/sarasin-partners/) | `dist/work/sarasin-partners/index.html:58` | Review the 20 MiB autoplay video. Test an optimised poster, `preload="none"`, and click-to-play. Compare initial transfer and Largest Contentful Paint in cold mobile Lighthouse runs. If autoplay is needed, test a short compressed preview. |
