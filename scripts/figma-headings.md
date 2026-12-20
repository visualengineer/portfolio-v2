# Portfolio headings to Figma

Save your HTML, then ask Codex “Sync Figma” or “Sync my portfolio headings to the orange and green Figma artboards using scripts/figma-headings.md.” Add a project folder name to limit the update.

The HTML is authoritative. The sync reads active h1 and h2 text inside header.hero-text in dist/work/<project>/index.html. It ignores comments, skips missing or duplicate headings and common placeholders, and leaves the rest of the page alone. It runs only on request.

## Running the sync in Codex

1. Read scripts/figma-headings.json and the Python script. Use the Figma plugin and figma-use skill with the mapped file key for JG - V2 - 2025. Target only the Role panel 🟠 page (1009:125511).
2. From the portfolio root run python3 scripts/sync-figma-headings.py to inspect the extracted text. Add optional folder names such as alvie-health. Review warnings on stderr.
3. Run the same command with --figma to generate the Figma Plugin API script. Send only stdout to use_figma in the mapped file. The Python command alone does not update Figma. Never run this against another file. The script checks frame IDs, orange or green suffix, page, text ancestry and styling before writing. It overwrites changed mapped headings, including any Figma-only edits.
4. Report skipped fields and any layout issues. Check an updated frame visually. If a layer was replaced, inspect the new structure before updating its ID in the mapping. Newly created frames require mapping.
