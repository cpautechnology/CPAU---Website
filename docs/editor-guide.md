# Editor Guide (Draft)

How to make common changes while the site is plain HTML. If CPAU moves to WordPress or another platform, this guide will be rewritten for it.

Open the folder in VS Code. Each page is one `.html` file. Look for the text you want to change, change it, save, and check the page in Live Server before publishing.

## Change a Helpline Number

Helpline numbers appear in three places:
1. `get-help.html`, in the list with `class="lines"`
2. The yellow "Need help now?" strip on `index.html`
3. The footer of **every** page (search all files with Ctrl+Shift+F in VS Code)

Change both the number people see and the `tel:` link, for example `<a href="tel:0800212121">0800 21 21 21</a>`. Call the new number yourself before publishing.

## Add a CPD Session or Event

In `cpd-supervision.html` and `news-events.html`, copy one `<li>` inside `<ul class="events">` and change it:

```html
<li><time datetime="2027-05-14"><span>14</span>May 2027</time><div><h3>Session title</h3><p>Format · Place · CPD points</p></div></li>
```

Keep the `datetime` in the form year-month-day. List events with the soonest first, and remove past ones.

## Add a News Item

In `news-events.html`, copy one `<article class="card">` and change the label, headline and summary.

## Add a Leader

In `about.html`, under "Leadership", copy the `<div class="card">` block and change the name and role.

## Images

- Use photos only with written consent from everyone shown. Never show clients.
- Resize photos to at most 1200 pixels wide and save them as JPEG or WebP under 200 KB, in `assets/img/`.
- Always write a short description in the `alt` text.

## Before You Publish Any Change

- Check the page on a phone.
- Click every link you added.
- Make sure no yellow **Confirm** tag is left on text you have now confirmed.

## If Something Breaks

Contact: {CONFIRM: web developer or support contact}
