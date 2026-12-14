# TestFlight and App Store distribution

## Apply the kickoff decisions

Check the seller, team, record, primary locale and territories before changing anything. For a paid app, confirm required agreements are active and verify the actual available price point, base storefront, currency, effective date and regional prices. Escalate a material mismatch. For in-app purchases or subscriptions match product IDs, durations, prices and availability to the tested paywall, restore path and submission. Check trial and renewal wording. Keep the download price, website, beta instructions and listing consistent.

Use the private App Review contact section for first and last name, reachable phone including country code and email. Reopen it and verify completeness for the candidate. Record only status. Confirm separate beta contact details where required. Test the review account and sample data when login is needed. Keep credentials in the designated private fields. Resolve owner-only compliance questions with the responsible person. Verify the public Support and Privacy URLs from the chosen host before copying them to the listing.

## Select the build

Find the highest build already uploaded for the app version. If the correct eligible build is already processed, reuse it. For a changed binary, assign a fresh build number. An update installed on several development devices can still be newer than the build testers receive. Track both explicitly.

Verify signing, entitlements, app icon, deployment target, supported device families, usage descriptions, applicable privacy manifests and bundled frameworks in the Release artifact. Check Apple's current SDK and upload requirements. Match the team, main bundle ID, version and build to the intended App Store Connect record. For a new record, use the agreed name, primary language, platform, registered bundle ID and a unique SKU. Preserve the existing record for updates. [Apple upload guidance](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/)

```sh
xcodebuild -project "$PROJECT" -scheme "$SCHEME" -configuration Release \
  -destination 'generic/platform=iOS' -archivePath "$ARCHIVE_PATH" archive
plutil -extract ApplicationProperties json -o - "$ARCHIVE_PATH/Info.plist"
```

The example above is for iOS. For a standalone Watch app use its distribution scheme and supported archive destination. Verify embedded apps and extensions in a companion archive. Use a fresh archive path. Upload via Xcode Organizer → Distribute App → App Store Connect or existing authorized release automation. Use standard App Store Connect distribution when external testers or public release are intended. “TestFlight Internal Only” restricts that upload. For CLI exports, inspect the installed Xcode's `-exportArchive` help and export options, including automatic build-number changes. Confirm the build number Apple actually receives. Keep signing keys, account sessions and API credentials in their configured stores.

| Owner's milestone | Action | Completion evidence |
| --- | --- | --- |
| Device build | Install the signed app over the intended development copy and launch it. | Exact physical model, OS, build and observed result. |
| Internal TestFlight | Assign the processed build to an internal group of eligible App Store Connect users. | Build and group status. Record a tester install only if observed. |
| External beta | Set up the internal group first if required by Apple's workflow, then the external group. For named testers, inspect current group membership and whether a public link is enabled before assigning the build. Use a separate private group if the existing audience is wider. Add the exact build, feedback address, review contact, sign-in instructions if applicable, and **What to Test**. Submit for TestFlight review when requested. | For “submit,” verify **Waiting for Review** or the subsequent review state on that build. For “start testing,” continue through approval and Start Testing or notification as applicable. Verify availability in the group. |
| Invite testers | Use named email invitations for a small private cohort. Enable a public TestFlight link only for an intended shareable audience. | Verify invited addresses or the intended public link and group. Distinguish invitations sent, accepted and installed. |
| Public review | On the App Store version, select the intended processed build and complete its store metadata. Add for Review, then submit the review draft when authorized. | Apple lists the version/build in a submitted public review. Beta approval is a separate state. |
| Public release | Use manual release by default when configuring a new public submission. Honor an explicit automatic release choice and check the existing setting for an update. For manual release, act after approval and when authorized for launch. | Verify the product page and availability in an intended storefront. |

Keep working through processing toward the requested milestone. If processing stalls or a network request times out, check Apple's build uploads, processing messages and the existing group or submission before retrying. Report a rejection or missing owner decision precisely. Never infer a successful upload, review submission or release from a local archive. [External TestFlight testing](https://developer.apple.com/help/app-store-connect/test-a-beta-version/invite-external-testers/) · [Public App Review submission](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app/)


## Before Add for Review

For every new app and update, run the physical-device review demo playbook. Verify the selected version and build, final video, seven private answers, saved attachment and release setting. Reopen the record after saving. Check Home, illustrated How-to, Support and Privacy signed out. Resolve gaps or document any explicit owner decision to proceed without optional evidence. Follow Apple’s actual requirements.

## Listing and handoff

Fit the name, subtitle, description, keywords, category and screenshots to the actual audience. Check the live marketing, support and privacy URLs from a signed-out browser. Review age rating, third-party content rights, encryption answers, privacy disclosures, pricing and territories for this app. Validate any relevant agreements, tax and banking status with the account holder. Leave unresolved declarations open until someone with the necessary evidence can answer them. [Apple App Privacy details](https://developer.apple.com/app-store/app-privacy-details/)

Write reviewer notes as a short hands-on exercise with sample content, working demo credentials if required, and a way to observe success. A metadata correction can often reuse an uploaded build. A binary change needs a new upload and a fresh check of the selected build. Refresh the product brief, illustrated instructions and listing images when the change alters what users see.

Keep a small release record in the project's existing documentation. Date each external status. Use a row per device or destination when builds differ.

### First submissions and information requests

For a first public submission, prepare reviewer notes covering purpose and audience, a short hands-on exercise, demo access or sample files, external services, regional differences, applicable rights or regulated activities, and the purchase model. For a second screen, accessory or live service, include both ends in the physical-device demo.

If Apple requests a recording, follow the message’s build, hardware, OS and delivery requirements. Verify the installed build and OS. Start at the Home Screen, launch the app and show the ordinary user flow with sample data. Include applicable account creation, sign-in and deletion, user-generated content and its actual safety controls, and access to paid features. Show the receiver or accessory when it is part of the result. Watch the finished recording and check reviewer access. Describe any missing control accurately.

On rejection, read every reviewer message and distinguish a specific defect from an information request. Answer every numbered item and include the evidence wherever Apple requests it, which can mean both the private review reply and saved Review Notes. Reuse the submitted build if the issue can be addressed with information alone. Track the attachment, reply, resubmission and resulting status separately.

| Destination | What the next agent needs |
| --- | --- |
| Source and devices | Source revision or dated snapshot, scheme, version/build, archive location, device/OS, checks passed and checks still open. |
| Website and media | Hosting project reference, preview and public origins, production checks, capture inventory and last verified support/privacy URLs. |
| Apple | Team and bundle identifier, app record, latest uploaded build, selected public build, group and review states, invitation status and release choice. |
| Next action | The next concrete step, owner, dependency and evidence needed to finish. Keep private credentials, real customer data and live access links out of the handoff. |
