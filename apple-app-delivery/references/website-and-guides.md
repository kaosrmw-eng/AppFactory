# Companion website and illustrated guides

Every full AppFactory launch includes the four destinations below on **either Base44 or OpenAI Sites**. Carry forward a recorded choice. For a new site with no decision, ask once, “Where should I build the companion site, Base44 or OpenAI Sites?” Explain the available account, editing workflow, domain options and expected costs for each. Offer both on equal terms. Keep an existing site and its links intact unless the owner requests a move. Respect narrower tasks such as a beta-only build.

## Plan the site from the tested app

Use one short story. Show the problem, let visitors see the interaction and finish with the result they will get. Use the app's actual artwork, color, type, terminology and realistic sample throughout. Give each product its own composition. Borrow the standard of finish from references and leave their identities, text, screenshots and features behind.

A utility might show a stack turning into an organized export. A live tool might replay one action on two synchronized screens. A learning app might offer one short, resettable exercise. Pick a demonstration that fits the app. Clearly label a simulation. Provide a still and text alternative for reduced motion. Keep a prominent next action and a short path to help. Skip features that add noise or imply capabilities the app lacks.

| Destination | Build and verify |
| --- | --- |
| **Home** | Put the outcome, product in use and main action near the top. Show a concise sequence of real benefits. Link directly to the illustrated guide. Before release use the guide or approved beta. After release verify and link the correct App Store product. |
| **How-to** | Use a dedicated page or a directly addressable guide section. Link it from Home and Support. Give each numbered step a real test screenshot or clean demo frame, the exact action and the expected change. Include prerequisites, finish, one common mistake and recovery. A teaser or video alone leaves the guide incomplete. |
| **Support** | Give it a stable public URL. Include getting started, task-specific troubleshooting, device and version guidance, a guide link and a working contact method. Explain what details help and what to keep private. Test the contact link or authorized delivery. |
| **Privacy** | Give it a separate public URL, effective date, responsible party and contact. Explain the app, site, support channel and providers separately. Cover collection, on-device content, optional transfers, purpose, recipients, tracking, retention, deletion and user choices as applicable. Check the actual code, SDKs, host settings, logs and App Privacy answers. Resolve unknowns before making claims. |

Keep navigation consistent. Make all four destinations reachable on a phone without hover. Include Home, How-to, Support and Privacy in the footer. A guide under Support must have its own working deep link. Use accessible headings, visible focus, keyboard navigation, useful alt text, large tap targets and readable contrast. Preserve line breaks and image proportions at phone, tablet and desktop widths.

## Choose one production path

Prepare the route map, copy, public image exports, metadata and acceptance checks while the platform decision is open. Build once on the chosen platform. Keep the same completion criteria if a host changes.

### Base44

1. Open the authorized workspace through its connector, editor or CLI. Match the app ID and published URL. Identify the latest editable source, checkpoint it and record the previous published revision. For a new site, create the designated project only within the agreed account and budget.
2. Build the four destinations with shared navigation and reusable guide steps. Upload approved derivatives as stable assets, bind each one to its step and check the rendered result. Confirm public read access to help and images while protecting private records. Test the actual page paths produced by the router.
3. Check preview, publish the reviewed changes when authorized and record the production URL. Verify production separately. For CLI use, discover supported operations through installed help. Check the project's current [Base44 domain settings](https://docs.base44.com/Setting-up-your-app/Setting-up-your-custom-domain) before changing DNS.

### OpenAI Sites

1. Use the owner's Sites workspace. Identify the existing Site ID, source, deployed version and audience, or create a new Site for the selected project. Record its previous version and preserve private access during preparation.
2. Use a static build for informational pages when sufficient. Package the pages, guide assets and metadata together. Confirm the publish directory contains the files referenced by direct links. Use a supported server feature for private form delivery or provide a verified contact link. Keep secrets out of client files.
3. Preview the actual build. Save and deploy the tested revision with the authorized visibility. Check deployment status and the returned URL. A working owner preview can still require login. Confirm anonymous access to all four destinations and images before using the URLs in a listing. Keep an existing audience unchanged unless authorized to change it.

If the chosen integration is unavailable, finish the portable source, asset map and exact deployment handoff. Record the missing access. Do not silently switch providers, publish a duplicate or use a private preview as a public URL.

## Verify the published experience

- For a form, request only the issue and reply address plus useful optional diagnostics. Deliver server-side to the designated recipient. Restrict case access to staff. Test validation, abuse protection, failure and authorized receipt. A success message alone cannot establish delivery.
- Use a legible favicon, title, description and absolute social image URL in the initial HTML. Inspect a real share preview and fetch the image anonymously. Use generic previews on private routes.
- In a fresh signed-out browser, follow every link, refresh every direct route and open every anchor from a cold start. Check headings and images for the intended page. A missing page can return HTTP 200 with Home. Test keyboard, narrow mobile, desktop and any replay or demo controls.
- Use a custom domain only when requested. Follow host-provided records, preserve unrelated DNS and email, check TLS, canonical redirects and old links. Keep the public origin separate from the API origin. Use one outward link builder for copy, share and email.
- For a shared feature, open a disposable app invitation in an independent browser. Check access, updates, late join, reconnect and stop as applicable. Test earlier persistent links on updates. Keep tokens out of captures and logs.
- Record the platform, revision, audience, four public URLs, tested devices, contact result, date and remaining issues. Repeat in production after changes. Compare the public links with the app and App Store Connect.

## Produce one illustrated walkthrough for web, app and store

**Storyboard the task before taking screenshots.** Pick a plausible sample that reads at phone size. Capture the starting workspace, the interaction that is hard to discover, and the finished result. For a menu, show it expanded. For a shared feature, include the recipient's actual screen. Use the same example and feature names across devices so readers can see what changes with the layout.

1. Seed a dedicated simulator test container with synthetic, licensed material. Make the locale, orientation, appearance, keyboard state and sample selection repeatable. Use a physical capture where a simulator cannot represent the feature.
2. Drive the actual app using XCUITest or manual steps. Wait for the target control or content to appear before capturing. Use stable accessibility identifiers for automated steps. Capture raw PNGs during the passing test and mark timecodes in the physical demo for the same steps. When extracting a frame, choose a sharp, settled state. Match the release build, remove private information and check every export visually. If a step lacks evidence, repeat it on the device. Keep the guide in draft until every step has a verified image. Never generate a substitute UI. Record build, screen state, model, display, language, orientation and pixel dimensions with each set.
3. If the simulator has multiple displays, use the active display selected in Simulator or Device Hub. Check the installed tool's display options with `xcrun simctl io help`. Visually compare both views. A screenshot API may return a different display from the one currently under test.
4. Make guide derivatives from the originals. Use a detail crop where a control is too small, restrained numbered callouts beside the relevant control, and matching captions that say what to tap and what happens. Keep marks clear of labels. Inspect the result at actual mobile reading size. Preserve the full frame for orientation and supply meaningful alt text.
5. Publish the guide on the site and put an easy-to-find guide in the app. Bundle concise help and optimized images when offline use matters. Reuse one capture inventory to map each device selector and article to its image. Click **every selector** and compare the displayed image with the actual device state. Check back navigation, offline help and the homepage CTA.
6. Prepare App Store exports separately. Lead with the outcome users get, then the most distinctive interactions. Retain the clean originals, normalize orientation, and confirm dimensions, image format and transparency against Apple's current requirements. Submit screenshots of the shipping interface for each required device class and locale. Mark compatibility-window images as references if the app now has a native tablet layout. [Apple screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/)

```sh
# On a booted, dedicated test simulator, after arranging the screen:
xcrun simctl io "$SIM_ID" screenshot "$RAW_PNG"
sips -g pixelWidth -g pixelHeight -g hasAlpha "$RAW_PNG"
# For XCUITest screenshot attachments, inspect the installed export options:
xcrun xcresulttool export attachments --help
```

Use the capture worksheet for build, locale, hardware, test or demo source, action, visible result, exact image, caption, alt text and placement. When a feature changes, replace the affected rows and verify every place that consumes them.
