# Isha Yoga West – how this site works

- **Program dates** come from the Google Sheet ("Programs" tab). Volunteers edit the sheet; GitHub rebuilds the site every 3 hours,
  or within minutes if "Update website now" / automatic publishing is set up. Setup: `_source/SETUP.md`.
- **Inquiries** from every page's form go to the sheet's "Inquiries" tab (Apps Script web app).
- **Everything else** (centres, phone numbers, addresses, page text) lives in `_source/data.py` and `_source/gen.py`.
  Edit on GitHub and commit – the site rebuilds by itself.

## Files

| File | What it is |
|---|---|
| `_source/data.py` | Settings, centres, program types. Programs can also be added here for testing. |
| `_source/gen.py` | Page templates; builds the whole site into `_site/`. |
| `_source/sheet_programs.py` | Downloads and reads the Programs sheet. Bad rows are reported in the build log and skipped. |
| `_source/apps-script.gs` | Google Sheet script (setup, inquiry form, publish button). Made by `make_sheet_kit.py`. |
| `_source/make_sheet_kit.py` | Re-run after adding/renaming a centre so the sheet's town list matches. |
| `_source/keywords.py`, `tracker.py` | Keyword tracker; the build refreshes `keyword-tracker.xlsx`. |
| `.github/workflows/build.yml` | The automatic build and publish. |

## Build on your own computer (optional)

```
python3 _source/gen.py _site          # build
cd _site && python3 -m http.server     # view at http://localhost:8000
```

## Adding a new program type later

Add an entry to `PROGRAM_TYPES` in `data.py`, run `python3 _source/make_sheet_kit.py`, paste the new `apps-script.gs`
into the sheet and run **Set up / repair tabs**. The new type then appears in the sheet's Program list.
