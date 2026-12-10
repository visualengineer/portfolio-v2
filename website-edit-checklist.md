# Website edit checklist

Line numbers refer to the source at the time of review and may move as edits are made.

| # | Status | Page URL | Source file and line | Edit |
|---|---|---|---|---|
| 2 | To do | [City Spare Space](https://jamesgarnham.com/work/city-spare-space/) | `dist/work/city-spare-space/index.html:124` | Story slide. Remove the source with `srcset="x"` and remove the `media` attribute from the remaining source. Keep the fallback image. |
| 3 | To do | [City Spare Space](https://jamesgarnham.com/work/city-spare-space/) | `dist/work/city-spare-space/index.html:133` | Market slide. Remove the source with `srcset="x"` and remove the `media` attribute from the remaining source. Keep the fallback image. |
| 5 | To do | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:62` | The 320w and 640w hero files are missing. Keep the working `src` and remove `srcset` and `sizes` for now. When smaller variants are available, restore both attributes using the actual image widths and a fallback size. |
| 6 | To do | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:118` | Style guide. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image. |
| 7 | To do | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:124` | Grid and mobile panels. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image. |
| 8 | To do | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:130` | Inner page header. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image. |
| 9 | To do | [Bates Wells](https://jamesgarnham.com/work/bates-wells/) | `dist/work/bates-wells/index.html:136` | People panel. Remove the mobile `<source>` pointing to My Stylist. Keep the Bates Wells image. |
| 13 | To do | [Homepage](https://jamesgarnham.com/) | `dist/index.html:5` | Set the viewport content to `width=device-width, initial-scale=1` so the page no longer sets a maximum zoom level. |
| 15 | To do | [Homepage](https://jamesgarnham.com/) | `dist/index.html:157` | Style homepage archive link and section at bottom. |
| 17 | Deferred | [Trinity London](https://jamesgarnham.com/work/trinity-london/) | `dist/work/trinity-london/index.html:72` | Use a paragraph for the case-study introduction. Preserve its existing typography with a scoped style if needed. |
| 25 | Deferred | [Homepage](https://jamesgarnham.com/) and [sandbox test page](https://jamesgarnham.com/sandbox/index-test.html) | `scss/home.scss:408` and `scss/sandbox/home-test.scss:501` | If keeping the test homepage, move the identical `.logo-strip` styles into one Sass partial and use it in both entry points. |
| 29 | To do | [Logos — OCD tile](https://jamesgarnham.com/work/logos/#ocd) | `dist/work/logos/index.html:277` | OCD moved here from the archive. Replace the tile’s Lorem ipsum overlay with the project introduction. |
| 36 | Deferred | [Co:mix](https://jamesgarnham.com/work/co-mix/) | `dist/work/co-mix/index.html:72`, `dist/work/co-mix/index.html:81`, and `dist/work/co-mix/index.html:91` | Replace the placeholder intro and copied Istesso content with Co:mix copy and artwork. Keep the existing brand guidelines image. |
| 38 | To decide | [About](https://jamesgarnham.com/about.html) | `dist/about.html:97`, `dist/about.html:100`, and `dist/about.html:123` | Either add a one-page CV PDF as a separate option or combine the CV links into a single option using the 2026 CV with references. All three links currently open the same PDF. |
