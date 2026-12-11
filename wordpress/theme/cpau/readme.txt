=== CPAU ===
Contributors: Clinical Psychologists Association Uganda
Requires at least: 6.0
Tested up to: 6.7
Requires PHP: 7.4
License: GPLv2 or later

Theme for the Clinical Psychologists Association Uganda (CPAU).

== Install ==

1. In WordPress, go to Appearance > Themes > Add New Theme > Upload Theme.
2. Choose "CPAU WordPress Theme.zip" and click Install Now, then Activate.
3. On activation the theme:
   - creates 17 pages: Home, About Us, What We Do, Get Help Now, Find a Clinical Psychologist,
     Membership, CPD and Supervision, Advocacy, News and Events, Resources, Committees, Merch,
     Gallery, Register Now, MyCPAU, Contact Us, Privacy Policy
   - makes "Home" the front page
   - builds the main menu: About, What We Do, Membership (CPD & Supervision), Advocacy + Events
     (Advocacy and Policy, Events), Resources (Get Help Now, How's the Day Going?), Contact
   It never overwrites a page that already exists with the same address.
4. Go to Settings > Permalinks, choose "Post name", and click Save.
5. Go to Appearance > Customize > CPAU settings:
   - enter the official CPAU email that should receive form messages
   - optionally enter the ERP web address and secret (see docs/erp-connection.md)
   - untick the draft notice bar when the site is ready to launch

== Updating an Existing Install ==

Upload the new zip and choose "Replace current with uploaded". New pages are added, but pages you have
already edited are not changed. To get the latest text on a page, delete that page (and empty the bin),
then switch to another theme and back. Rearrange the menu once in Appearance > Menus if it differs.
If an old "I'm Here!" or "Sessions" page exists, delete it: those pages were removed.

== Forms ==

Register Now (membership application with MyCPAU account), Contact, Committees (expression of interest
with personal statement), Merch and The CPAU Brief (newsletter signup) are built in. They email the address set in CPAU settings. Many hosts block plain PHP mail,
so install an SMTP plugin (for example WP Mail SMTP) and connect it to CPAU's email account.
Send a test message from each form before launch.

== Editing Pages ==

Each page is made of Custom HTML blocks. Open a page in the editor and change the text inside the blocks.
Keep the class="..." parts as they are: they control the design.

To add news, use Posts. To show posts on News and events, either add a "Latest Posts" block to that page,
or set it as the Posts page under Settings > Reading.

== Before Launch ==

Work through docs/confirm-list.md in the website source. Every yellow Confirm tag on the site is on that list.
