/**
 * CPAU website → ERP receiver (Google Apps Script)
 *
 * Paste this into the Google Sheet that the CPAU AppSheet ERP reads from
 * (Extensions > Apps Script), set SECRET, then Deploy > New deployment > Web app.
 * Every form sent on the WordPress site lands as a new row on its own tab,
 * and AppSheet picks the rows up like any other data.
 */
const SECRET = 'change-this-to-a-long-random-word'; // the same word goes in WordPress > Customize > CPAU Settings

const TABS = {
  membership: 'Membership Applications',
  register: 'Session Registrations',
  checkin: 'Attendance',
  committee: 'Committee Applications',
  merch: 'Merch Orders',
  contact: 'Website Messages',
};

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const data = JSON.parse(e.postData.contents);
    if (data.secret !== SECRET) return reply('forbidden');

    const ss = SpreadsheetApp.getActive();
    const tab = TABS[data.form] || 'Other Forms';
    const sheet = ss.getSheetByName(tab) || ss.insertSheet(tab);
    const fields = data.fields || {};
    const base = { 'Received': data.submitted_at, 'Form': data.form, 'Name': data.name, 'Email': data.email, 'Status': 'New' };

    // Header row: created on first use, extended if a form gains a field later
    let head = sheet.getLastRow() === 0 ? [] : sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
    Object.keys(base).concat(Object.keys(fields)).forEach(function (h) {
      if (head.indexOf(h) === -1) {
        head.push(h);
        sheet.getRange(1, head.length).setValue(h).setFontWeight('bold');
      }
    });

    const row = head.map(function (h) {
      if (h in base) return base[h];
      return h in fields ? fields[h] : '';
    });
    sheet.appendRow(row);
    return reply('ok');
  } catch (err) {
    return reply('error: ' + err);
  } finally {
    lock.releaseLock();
  }
}

function reply(text) {
  return ContentService.createTextOutput(text).setMimeType(ContentService.MimeType.TEXT);
}
