---
page_id: delete
title: "ALM4GEST data deletion request"
---

Last updated: January 1, 2027

You can ask for data stored on the server for ALM4GEST (including its browser version, the "Web Version"; together, the "App") to be deleted.
The App has no account sign-up with an email address or password.
The server data you can ask us to delete, and the identifier each type is tied to, are as follows.

| What is stored | Identifier it is tied to | How to delete it in the App |
| --- | --- | --- |
| Friend feature registration (friend code, relationships with other users, records shown to friends, profile, and icon image), content stored so that it can be used in the Web Version and on other devices, and support purchase data | Friend code | In the mobile app: Friends → "Visibility" at the top right → Common → "Stop using friends" |
| Link with the Web Version | Friend code | In the mobile app: Settings → "Link with web version" → "Unlink" next to the browser<br>In the Web Version: Settings → "Link with phone app" → "Unlink" |
| Published tier lists | Share code | Tier List → open that list → the share icon ("Share code for this list") → "Private" → "Confirm" |
| AP records, bingo cards you have made, and votes | Friend code | By email, as below |
| Community tips posts | Friend code | Song details → "Community tips" → "…" on your post → "Delete"<br>After you stop using the friend feature: by email, as below |
| Backup (a full set of the data on your device) | Restore code (shown as "Backup code" in the App) | In the mobile app: Settings → "Delete cloud backup" |
| Play data used to build all-player statistics | Per-game player code (DDR code, SDVX ID, GITADORA ID, Pop'n friend ID, IIDX ID, INFINITAS ID) | By email, as below |

In some cases, "Stop using friends" does not delete the data.

- If you use the same friend code on more than one device, the data is deleted when you do this on the last device.
- If you linked with the Web Version after you stopped using the friend feature, this does not delete the data. Request deletion by email, as below. Your friend code is shown on your profile in the Web Version while it is linked.
- Records of score attacks you joined and challenges you sent to friends are not deleted by this. They remain only for the periods in section 10 of the privacy policy.

Data on your device is deleted when you uninstall the mobile app. However, workouts written to your device's health app remain. Delete them in the health app. On iPhone, your restore code and the key used to verify you in the friend feature may also remain in the keychain (where iPhone stores passwords and similar data) after you uninstall.

## Deleting records in the Web Version

You can delete the Web Version records stored in your browser in these ways.

1. Delete everything: delete the site data for app.alm4gest.com in your browser's settings.
2. Delete the records of one account only: in the Web Version, under Settings → "Data" → "Accounts", press the trash can icon for that account, then press "Delete". You cannot delete the account in use.

Either way, data stored on the server and the link remain. Delete data on the server as shown in the table above.

## Requesting by email

To: [kawaguchi.ek@gmail.com](mailto:kawaguchi.ek@gmail.com)

Subject: ALM4GEST data deletion

Include these two things in the body.

1. What you want deleted (one of the rows above, or "everything")
2. The matching identifier (friend code, share code, restore code, or player code)

Your friend code is on your profile, your restore code is under Settings → "Cloud sync (backup)", and a share code is under "Share code for this list" on the tier list.
You can find your player code on the official site of each game.
If you can no longer open the App, send whichever identifiers you know.

We delete the data within a reasonable period after receiving your request and reply when it is done.

## What gets deleted

- Data tied to the identifier in your request is deleted from the server.
- Statistics already aggregated so that no individual can be identified (per-chart average scores, clear rates, and similar) cannot be traced back to the original data, so they are not covered.
- Usage information (Google Analytics for Firebase) is not linked to your player code, so we cannot delete it for an individual user. It is deleted automatically once Google's retention period has passed.
- Browsing history (such as the names of screens and pages viewed and the date and time) is not linked to player codes or similar information, so we cannot identify the relevant records and cannot delete them individually. They are deleted automatically after the retention period in section 10 of the privacy policy. You can stop any further browsing history from being sent as described in section 2 of the privacy policy.
- Records that friends imported to their own devices while you were friends remain on those devices.

See the [privacy policy](/en/privacy) for the full details.
