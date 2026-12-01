# Isha Yoga West – one-time setup (about 30 minutes, done once by the team)

After this, volunteers only ever touch the Google Sheet.

```
Google Sheet "Programs" tab  ──(published CSV, read every 3 h or on "Update website now")──►  GitHub Action builds the site  ──►  website
Website inquiry form  ──(Apps Script web app)──►  Google Sheet "Inquiries" tab  (+ optional email)
```

## Part A – Google Sheet (Google account that will own the data, e.g. the centre's Gmail)

1. **Create the sheet.** Google Drive → New → Google Sheets. Name it `Isha Yoga West`.
   (Or upload `_source/Isha_Yoga_West_sheet.xlsx` and open it with Google Sheets – it already has the tabs.)
2. **Add the script.** Extensions → Apps Script. Delete what is there, paste everything from `_source/apps-script.gs`, click Save.
3. **Run setup once.** In the Apps Script editor choose the function `setupSheet` → Run → allow the permissions.
   Back in the sheet (reload it) you now have the **Programs** and **Inquiries** tabs and an **Isha Yoga West** menu.
4. **Publish ONLY the Programs tab.** File → Share → Publish to web → in the first box choose **Programs** (not "Entire document"),
   in the second box choose **Comma-separated values (.csv)** → Publish → copy the link.
   Never publish the Inquiries tab – it holds people's phone numbers.
5. **Connect the inquiry form and the volunteer app.** Apps Script editor → Deploy → New deployment → type **Web app** →
   Execute as: **Me**, Who has access: **Anyone** → Deploy → copy the **Web app URL**.
   The same URL is the website's inquiry form endpoint *and* the volunteer app (open it in a browser).
6. *(Optional)* Email for every inquiry: Apps Script → Project settings → Script properties → add `NOTIFY_EMAIL` = the email address.

## Part B – GitHub (the team's new account / repository)

1. Create a repository (e.g. `isha-yoga-west`) and upload everything from this folder (`_source`, `images`, `.github`, `README.md`).
2. Settings → Pages → Build and deployment → Source: **GitHub Actions**. Add the custom domain there when it is ready.
3. Settings → Secrets and variables → Actions → **Variables** tab → New variable:
   `PROGRAMS_CSV_URL` = the CSV link from Part A step 4.
4. In `_source/data.py` set:
   - `"domain"` = the final website address
   - `"form_endpoint"` = the Web app URL from Part A step 5
   - phone numbers (see the list of open items)
   Commit – the site builds and publishes by itself (Actions tab shows progress, about 1–2 minutes).

## Part C – "Update website now" button (optional, makes updates appear in minutes instead of up to 3 hours)

1. GitHub → your profile picture → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate:
   Repository access: only this repository · Permissions: **Actions: Read and write** · Expiration: 1 year (put a reminder to renew).
2. Apps Script → Project settings → Script properties → add
   `GITHUB_REPO` = `owner/isha-yoga-west` and `GITHUB_TOKEN` = the token.
3. In the sheet: menu **Isha Yoga West → Turn on automatic publishing**. From now on, any change to the Programs tab goes live
   within about 15 minutes. The menu item **Update website now** publishes immediately.

Without Part C the website still updates by itself every hour.

---

## For volunteers – adding a program (தன்னார்வலர்களுக்கு)

Volunteers do **not** need the sheet or GitHub. They open the **volunteer app link** (the Apps Script web app URL) in any browser,
log in with the username and password from the **Volunteers** tab, and fill the form:

1. **நிகழ்ச்சி / Event** – 7-day program, Sathsang, Surya Kriya … (and an optional name, e.g. "டிசம்பர் சத்சங்கம்").
2. **ஊர் / Place** – from the list. For Sathsang the saved venue for that town appears as a one-tap button.
3. **Dates** – the end date fills itself (7 days for the Isha Yoga program, same day for others).
4. **Time, venue, map link, registration link, fee, photo** – all optional except time/venue are recommended.
5. **Save** – the row lands in the **Programs** tab and the website updates within minutes (or within the hour).

Finished programs disappear from the website the day after they end, and move to the **Past programs** tab every night.
**Adding a volunteer:** add a row in the **Volunteers** tab (Name, Username, Password, Active = Yes; optionally a Town to limit them to one town).
Set Active = No to remove someone.

**Inquiries tab:** each website inquiry appears as a new row with Status `New`. Call the person, then change Status
(Called / Registered / Not interested / Call later) and write your name in *Volunteer*. Use Data → Create a filter to see only your town.
