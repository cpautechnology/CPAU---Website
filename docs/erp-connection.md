# Connecting the Website to the CPAU ERP

The website is the front door and the AppSheet ERP is the back office. Every form on the WordPress site already emails CPAU. Once this connection is switched on, each form also lands as a new row in the Google Sheet behind the ERP, so nobody has to type it in again.

| Website form | Page | ERP sheet tab |
|---|---|---|
| Membership application | Membership | Membership Applications |
| Register for a session | Register for a Session | Session Registrations |
| I'm Here! sign-in | I'm Here! | Attendance |
| Expression of interest | Committees | Committee Applications |
| Merch order | Merch | Merch Orders |
| Contact message | Contact Us | Website Messages |

Each row carries the date and time received, the form, the person's name and email, every field they filled in, and a Status of "New" for staff to update in AppSheet.

## Switch It On (About 15 Minutes)

1. Open the Google Sheet the ERP reads from, then go to Extensions, then Apps Script
2. Paste in everything from `apps-script-receiver.gs` and change `SECRET` to a long random word
3. Choose Deploy, then New deployment, then Web app. Set "Execute as" to yourself and "Who has access" to Anyone, then copy the web app address
4. In WordPress, go to Appearance, then Customize, then CPAU Settings. Paste the address into "ERP web address for form submissions" and the same secret word into "ERP shared secret"
5. Send a test from each form and check that a row appears on the right tab
6. In AppSheet, add each new tab as a table so staff can see and work the rows

## Good to Know

- This works with AppSheet Core and Google Sheets. It doesn't need the AppSheet API or a paid database
- If the ERP is unreachable, the email to CPAU still goes out, so no submission is lost
- Receipt numbers are issued in the ERP, never by the website, so there's one numbering sequence
- Payments made through a mobile money or card gateway should report back to the website server, which passes them on the same way
- The plain HTML version of the site doesn't send forms. Only the WordPress version does
