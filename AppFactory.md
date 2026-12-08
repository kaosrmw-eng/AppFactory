# AppFactory for iPhone and iPad

**Standalone agent edition · Version 1.0.1 · Rich Washburn**  
Attach this file to a chat. Try “Use AppFactory to help me explore an idea and build the first version I can try.” The workflows and worksheets are included below. Your agent can use the tools available in your own project.

Meet the owner at their current milestone. Speak in terms of what people can do with the product. Use the owner's tools, accounts, brand and budget. The author's metadata identifies the skill creator and belongs only to this package.

## Start the conversation

- **Only an idea.** Ask the smallest question that would change the design. A good opener is “Who would use this, and what were they trying to do the last time they needed it?” If they already gave that example, sketch the first interaction. Offer a concrete choice and explain how it changes what users experience. Give them room to revise the idea before scaffolding a project.
- **A prototype or existing app.** Read its instructions, inspect its entry point, run the main flow when possible, and find its latest build and release record. Start with the gap between the observed product and the requested change. Preserve the existing app identity, data and working features.
- **A named milestone.** A request to install an update, refresh store screenshots or stage a beta can go straight to that workflow. Check only the prerequisites it needs. A returning owner should not have to repeat decisions captured in the project's handoff.

## Move from conversation to working software

1. **Define the smallest useful result.** Capture the user, their real task, the outcome, the first version and what can wait. Compare native, web and hybrid options when the choice is open. Identify the riskiest assumption and a cheap way to test it. When payment, identity, data collection or essential hardware shapes the design, run the applicable review preflight rows now. Use the [idea workshop](#idea-workshop-and-first-prototype) and the [product brief](#product-brief) as needed.
2. **Build one complete path.** When implementation is in scope, scaffold or reuse the project, build the path through its normal UI, then show it working with sample data. For Apple builds, use [native development and device testing](#native-development-and-device-testing). If only brainstorming was requested, stop at the agreed concept or prototype brief.
3. **Iterate with the owner.** Give them a short task to try. Ask what felt slow, unclear or missing. Turn the feedback into one observable acceptance check, make the change and replay the earlier journey. Update the brief when a product decision changes. If the prototype is enough for today's goal, hand it over at that point.
4. **Prepare for other people.** Screen the chosen design using [review preflight](#review-preflight) before committing to accounts, payments, sensitive data or essential hardware. Use the [website and illustrated guide playbook](#companion-website-and-illustrated-guides) when teaching users or preparing a listing. Reuse a representative journey across the beta, support articles and screenshots.
5. **Distribute to the requested audience.** Follow [Apple distribution](#testflight-and-app-store-distribution). Track device builds, internal testing, external review, invitations, public review and public availability independently. Default a new store submission to manual release unless the owner chooses automatic release.
6. **Operate and hand off.** Use the [maintenance playbook](#maintain-a-published-product) and adapt the [release record](#release-record) to the project's existing docs. Report exact build, destination, observed result and outstanding decision. Keep the next agent's starting point current.

## Authority follows the project

| Action | How to proceed |
| --- | --- |
| Local, reversible work within scope | Inspect the project, edit code, run tests, prepare fixtures, draft assets and metadata, and verify locally. For a shared branch or device, preserve existing work. |
| External commitments | Check the owner's existing authorization for the exact account, action, audience and cost. Get a decision when scope is missing for purchases, new paid infrastructure, device registration, domain/DNS changes, deployment, binary uploads, invitations, review submission or public release. Carry clear prior authorization forward. |
| Owner-only or sensitive decisions | Keep passwords, signing keys and tokens in approved stores. Have the owner enter passcodes and handle binding agreements or attestations requiring their authority. Record unknown privacy or rights answers for the responsible person. Use project-scoped synthetic data for demos. |
| Recovery | On a timeout, inspect the remote state before retrying a mutation. Preserve production data and security settings. Resolve an ambiguous account, destructive operation or scope change with the owner before acting. Continue independent local work while waiting. |

If the environment lacks a capability, say exactly which milestone is affected and perform the useful work that is available. An entire project does not need to wait for a domain, a developer membership or a connected phone.


## Idea workshop and first prototype

**First exchange.** Listen for a person, a situation and a desired outcome. If the request is “I want an app for rehearsals,” ask for a recent rehearsal where something went wrong. If the answer is “the director keeps losing notes between run-throughs,” offer a first interaction: tap a scene, dictate or type a note, then find it at the next rehearsal. Ask which moment matters most. Defer a cast directory or shared accounts unless another person's participation is essential.

**Test feasibility before choosing tools.** Write the journey in three to five actions. What has to work offline? Does anybody else receive data? Is an Apple-only feature, sensor, accessory, low latency or background behavior essential? Compare the smallest viable implementation options only where the trade-off changes the product. Identify licensing, privacy, review, recurring costs and dependencies that could invalidate the idea. When offline records suffice, local storage is a useful starting point. When collaboration is the promise, prototype both ends early.

**Progressive prerequisites.** Explain a tool or cost when it affects the next milestone.

| Milestone | What the owner needs now |
| --- | --- |
| Explore | An example task and a place to keep decisions. A conversation or paper screen flow can establish whether a prototype is worth building. |
| Prototype | A workspace under their control. Use existing source control or create a local repository when appropriate. For native compilation, use a Mac with full Xcode or an authorized macOS runner. Elsewhere, draft a clickable web prototype or screen flow and label its limits. |
| Device | A compatible iPhone or iPad for hardware behavior. A personal Apple Account can enable limited local device testing. Check signing, pairing and Developer Mode when the owner is ready to install. |
| External beta or store | An eligible Apple Developer Program team and an App Store Connect role with access to the app. Check current regional enrollment terms, membership and distribution eligibility. A login alone does not establish signing or upload rights. |
| Hosted features | Discover the existing host first. Estimate domain, storage, traffic, backend and email costs from expected use. Separate one-time purchases, recurring fees and unknowns. Obtain spending authority before provisioning. |

[Apple membership and access](https://developer.apple.com/help/account/basics/about-your-developer-account)

**Move into implementation.** If the owner wants a build and the first workflow is clear, fill a brief in the project's own docs and proceed. For a new native app, start with an Xcode iOS App target using SwiftUI or the project's chosen stack, a shared scheme, and only the device families and capabilities in scope. Use a local working identifier for a prototype. Set the owner's final team and unique bundle ID before registering services. Create isolated fixture storage and one realistic sample. Use the actual persistence path for a save/reopen claim. Build and launch the first screen, implement the complete interaction, then test it from a fresh launch. Use a wireframe or stub for an uncertain dependency and identify exactly which behavior is simulated.

**Demo and revise.** Show one screenshot or running interaction and a plain-language result, for example “I recorded a note for Act II, closed the app, and found it under Act II after reopening.” Offer one meaningful iteration, such as faster capture versus easier retrieval. Record what the owner chose, why, and what would demonstrate improvement. When moving toward beta, choose the target audience and one task whose success a tester can describe.


## Product brief

Use a working name. Fill what is known and record assumptions the owner can correct.

| Decision | Project answer |
| --- | --- |
| Who needs this and in what situation? | |
| Current workaround and why someone would switch | |
| First successful task and observable result | |
| First version, with the features deferred | |
| Intended devices, accessibility and offline needs | |
| Local, shared or hosted data and who can access it | |
| Native, web or combined approach and why | |
| Business model, dependencies, costs or unresolved review questions | |
| Riskiest assumption and cheapest experiment | |

### First iteration

Write the entry point, user action and expected result. Name the sample data and a test for reopening, denial, failure or interrupted work when relevant. Record what the prototype actually demonstrates and what is still simulated.

### Next decision

Record the feedback, chosen change, and one acceptance check. Name the requested destination for this iteration.


## Review preflight

Run this screen while a design can still change and revisit affected rows before submission. Record each applicable decision, implementation evidence and open question. Check the current guidance for the launch storefronts and business model. The account holder owns the final declarations. [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

| Trigger | Design decision and verification |
| --- | --- |
| Every app, particularly a web wrapper | Explain the lasting user value and demonstrate the completed workflow. For a native submission, assess minimum functionality under 4.2 before investing in a wrapper. |
| Digital unlocks, subscriptions or purchases | Check 3.1 and storefront-specific terms and exceptions. If in-app purchase applies, design the StoreKit flow, entitlement persistence, cancellation and restoration for restorable purchases. Test with Apple's sandbox. A paid app download is a separate pricing choice. |
| The app supports account creation | Provide initiation of account deletion inside the app where required. Trace deletion of associated data, retention exceptions and confirmation. Exercise it with a disposable account. |
| Third-party or social login for the primary account | Evaluate 4.8 exceptions and equivalent login requirements. Assess Sign in with Apple as an option and test the chosen flow, including hidden email when applicable. |
| Sensitive permissions or SDKs | Inventory purpose strings, denial paths, SDK behavior, required-reason APIs and applicable privacy manifests/signatures. Compare observed collection and tracking with App Privacy answers and the public policy. |
| Third-party content, minors, regulated use or international sales | Verify licenses for code, fonts, sample media and content. Identify region- and audience-specific restrictions with the owner before choosing territories or making claims. |
| A reviewer needs a login, accessory, outside service, or unusual hardware | Give reproducible steps, access to a working demo and any lawful sample data. Where the feature is hard to reproduce, prepare a short recording of the submitted build running on a physical device and interacting with the accessory. Follow any specific Apple request. Verify reviewers can open the material without a personal account. |

For unresolved items, identify which milestone is affected. A missing vendor retention answer can hold a public disclosure while local work proceeds. Make a separate assessment for any external test handling real user data. [Apple privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files) · [App Privacy details](https://developer.apple.com/app-store/app-privacy-details/)


## Native development and device testing

Read the new project's brief, repository instructions, build scripts and latest release notes. A handoff from another project supplies techniques. The current owner supplies product decisions, accounts, destinations and authority. Resolve what you can from the current project before asking questions.

| Discover | How to check | Decision it enables |
| --- | --- | --- |
| Native project and toolchain | Locate the workspace or project, shared scheme, app target, dependency manager, full Xcode installation, installed SDKs and simulator runtimes. | Use the project's normal build entry point. On a machine without Xcode, use an authorized Mac or macOS CI runner for native work. The web and documentation work can proceed elsewhere. |
| Signing and Apple access | Inspect Release settings for all embedded targets. Verify the intended team in Xcode and the account's access to the app in App Store Connect separately. Check whether an eligible archive or processed build already exists. | Select the correct app, reuse an eligible build, or choose a new build number. Similar display names are common across teams. Match bundle ID, team and version. |
| Test equipment | Inventory physical devices and simulators separately. Record device family, OS, orientation and, where applicable, active display. Ask which physical device the owner intends to update if ambiguous. | Decide which flows need real hardware and which can be automated. |
| Website and domain (when relevant) | Look for the existing host and project configuration. For Base44, discover its CLI, connector or an authorized editor session. Identify the workspace, app ID, preview, published URL, desired public domain and DNS owner. | Update the intended site. Create one only when the project needs a new site. A working editor session alone establishes no DNS access. |
| Browser and media | Discover the project's browser tests, Playwright or an equivalent browser driver, XCUITest, simulator capture and an image inspector such as Preview or `sips`. | Choose a repeatable capture path and an independent signed-out browser for acceptance tests. |
| Release decisions | Find the product name, supported device families, languages, support destination, business owner, beta audience, and public release preference. Obtain pricing, rights or territory decisions when the relevant milestone needs them. | Avoid importing another project's brand, contacts, disclosures, pricing or invitation list. |

On a Mac, run these read-only checks from the repo. If a tool is absent, record the fallback. Prefer the project's installed versions and existing credentials.

```sh
xcode-select -p
xcodebuild -version
xcrun --find simctl
xcrun --find devicectl
xcodebuild -showsdks
xcrun simctl list runtimes
xcrun simctl list devices available
xcrun devicectl list devices
```

If the active developer directory points to Command Line Tools, locate the installed Xcode app and set `DEVELOPER_DIR` to its `Contents/Developer` for the command. Carry it into each fresh agent shell. If a sandbox blocks CoreSimulator, USB, Keychain or signing, retry through the environment's authorized host access for that operation. Distinguish a missing runtime from a denied host service before installing anything.


### Build and verify a real user journey

Write down the user's starting state, the action they take, the visible result, and what should survive closing the app. Choose one representative task that can become a device test, website demonstration and reviewer walkthrough. For example, in a field journal, create a sample observation, add a photo, reopen it, and export it for a colleague. Let the new app's purpose determine the example.

Start with an end-to-end slice through the normal UI. Reuse the project's frameworks, storage and accessibility identifiers. On a migration, inventory existing documents, identifiers and links, then exercise opening them after an in-place update. When the app owns user-created records, cover create, find, edit, delete and recovery according to the intended design. Use synthetic fixtures; keep real user documents and invitations out of test runs.

These command examples use shell variables populated from the discovery step. Set `PROJECT` or `WORKSPACE`, `SCHEME`, `SIM_ID`, `DEVICE_ID`, `BUNDLE_ID` and artifact paths for the current app. Substitute `-workspace "$WORKSPACE"` throughout for a workspace-based build.

```sh
xcodebuild -list -project "$PROJECT"
xcodebuild -project "$PROJECT" -scheme "$SCHEME" -showdestinations
xcodebuild -project "$PROJECT" -scheme "$SCHEME" \
  -destination "platform=iOS Simulator,id=$SIM_ID" build
# If the scheme has tests, use a fresh result bundle path.
xcodebuild -project "$PROJECT" -scheme "$SCHEME" \
  -destination "platform=iOS Simulator,id=$SIM_ID" \
  -resultBundlePath "$RESULT_BUNDLE" test
```

For a device install, build for the selected physical destination using the intended configuration and development team. Locate the product using Xcode's build settings (`TARGET_BUILD_DIR` and `FULL_PRODUCT_NAME` for the app target). Inspect its Info.plist for bundle ID, marketing version and build number. A simulator binary and a device binary are different products.

```sh
xcodebuild -project "$PROJECT" -scheme "$SCHEME" -configuration Release \
  -destination "id=$DEVICE_ID" -derivedDataPath "$DERIVED_DATA" build
xcrun devicectl device install app --device "$DEVICE_ID" "$DEVICE_APP_PATH"
xcrun devicectl device process launch --device "$DEVICE_ID" "$BUNDLE_ID"
```

Use Xcode's signing/provisioning workflow if the device profile needs updating. Device registration can consume a team device slot. Confirm the team and authority for registration if still open. Leave trust, unlock, passcode and Developer Mode prompts to the person holding the device. Prefer an in-place install for upgrade testing. An XCTest runner can appear as a second app with a generic icon. If cleanup is requested, identify the runner by its own bundle ID before removing it.

Test interfaces at their actual sizes, including small phones, supported iPad layouts, keyboard or stylus modes, rotation, and alternate displays relevant to the app. Record **installed**, **launched** and **workflow passed** separately for each device. A launch check on a tablet does not establish that its primary workflow passed.


## Companion website and illustrated guides

For a distribution-only project, prioritize a publicly reachable support resource with usable contact information and a privacy policy that matches the app. A marketing site, custom domain and support case system are separate scope choices. For a full product site, use the sections below. If a host already exists, keep its deployment process, access controls and canonical domain. For a new site, Base44 is the preferred worked example when it fits the owner's needs and budget. A static site on the current host is sufficient when only public information is needed.


**Base44 path.** Start from the linked app's latest state. Identify whether the editor or a local checkout is the source of truth, checkpoint it, and inspect changes before publishing. Use `command -v base44` to discover a local CLI. Use the CLI's installed help to identify supported linking, development and deployment commands. When the CLI is unavailable, use the connected project's remote tools or editor. Verify the workspace and app ID before a write. Treat preview and production as separate destinations. [Base44 documentation](https://docs.base44.com/)

| Surface | Deliverable and acceptance check |
| --- | --- |
| Landing | Use a hero that shows the app doing its main job, a one-sentence promise and one useful next action. Before public release, point the action to the guide or an authorized beta. Publish a store link once it resolves in an intended storefront. |
| How It Works | Give the homepage button a real destination or working section anchor. Show the user's first successful task, where to find important controls, and how to tell it worked. Check the button from a fresh homepage load and open the guide directly. |
| Support | Use a short structured form when requested. Collect the issue and a reply address, with app version or device when helpful. Route delivery on the server to the configured recipient. If platform case history is needed, restrict records to support staff. Test validation, abuse controls, failure feedback and an authorized test delivery. A success message alone does not prove receipt. |
| Privacy | Describe the shipped app, companion site and their providers. Inventory local data, optional uploads or profiles, website analytics, support submissions, access, deletion and retention. Check actual platform settings. Record unresolved provider questions and their owner. Use only substantiated claims in the policy and corresponding App Privacy answers. |
| Brand and sharing | Prepare an app icon from the app's own identity. Make a favicon legible at tab size and an Open Graph card legible in a message preview. Test the public page's initial HTML for title, description and absolute image URL. Fetch the image anonymously. Use generic preview art on private links to avoid disclosing user content. |

Configure the public origin separately from any provider API or relay origin. Use one public URL builder for Copy, the system share sheet, email and other outward-facing links. For a domain migration, preserve saved identifiers and verify an older invitation alongside a newly generated one when the design promises persistence.

When a custom domain is in scope, use the DNS records the chosen host supplies for this app. Check apex and www where configured, canonical redirects, trusted TLS and deep routes such as support and privacy. Use a browser for links containing a fragment because the fragment stays on the client. Try a direct load and a refresh on every deep route. [Base44 custom domains](https://docs.base44.com/Setting-up-your-app/Setting-up-your-custom-domain)

```sh
dig +short "$DOMAIN"
curl -sSIL "https://$DOMAIN/"
curl -fsSL "https://$DOMAIN/privacy" -o "$PRIVACY_HTML"
```

Inspect the final URL and rendered content. A fallback homepage can return HTTP 200 for a broken route. For apps with a live or shared feature, exercise a disposable session from the native app to an independent browser on the deployed site. Open the exact copied invitation, test the access rule, change something on the sender, and observe the result on the receiver. Cover background/foreground, reconnect, late join and stop if the feature promises those behaviors. Use a physical network transition when claiming cellular coverage. Keep invitation secrets out of logs and screenshots.


### Produce one illustrated walkthrough for web, app and store

**Storyboard the task before taking screenshots.** Pick a plausible sample that reads at phone size. Capture the starting workspace, the interaction that is hard to discover, and the finished result. For a menu, show it expanded. For a shared feature, include the recipient's actual screen. Use the same example and feature names across devices so readers can see what changes with the layout.

1. Seed a dedicated simulator test container with synthetic, licensed material. Make the locale, orientation, appearance, keyboard state and sample selection repeatable. Use a physical capture where a simulator cannot represent the feature.
2. Drive the actual app using XCUITest or manual steps. Wait for the target control or content to appear before capturing. Use stable accessibility identifiers for automated steps. Capture raw PNGs before adding labels. Record build, screen state, model, display, language, orientation and pixel dimensions with each set.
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

A useful capture inventory row looks like `build | locale | device/display | screen state | raw file | guide caption | web/app/store use`. When a feature changes, replace the affected rows and verify every place that consumes them.


## TestFlight and App Store distribution

Find the highest build already uploaded for the app version. If the correct eligible build is already processed, reuse it. For a changed binary, assign a fresh build number. An update installed on several development devices can still be newer than the build testers receive. Track both explicitly.

Verify signing, entitlements, app icon, deployment target, supported device families, usage descriptions, applicable privacy manifests and bundled frameworks in the Release artifact. Check Apple's current SDK and upload requirements. Match the team, main bundle ID, version and build to the intended App Store Connect record. For a new record, use the agreed name, primary language, platform, registered bundle ID and a unique SKU. Preserve the existing record for updates. [Apple upload guidance](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/)

```sh
xcodebuild -project "$PROJECT" -scheme "$SCHEME" -configuration Release \
  -destination 'generic/platform=iOS' -archivePath "$ARCHIVE_PATH" archive
plutil -extract ApplicationProperties json -o - "$ARCHIVE_PATH/Info.plist"
```

Use a fresh archive path. Upload via Xcode Organizer → Distribute App → App Store Connect or existing authorized release automation. Use standard App Store Connect distribution when external testers or public release are intended. “TestFlight Internal Only” restricts that upload. For CLI exports, inspect the installed Xcode's `-exportArchive` help and export options, including automatic build-number changes. Confirm the build number Apple actually receives. Keep signing keys, account sessions and API credentials in their configured stores.

| Owner's milestone | Action | Completion evidence |
| --- | --- | --- |
| Device build | Install the signed app over the intended development copy and launch it. | Exact physical model, OS, build and observed result. |
| Internal TestFlight | Assign the processed build to an internal group of eligible App Store Connect users. | Build and group status. Record a tester install only if observed. |
| External beta | Set up the internal group first if required by Apple's workflow, then the external group. For named testers, inspect current group membership and whether a public link is enabled before assigning the build. Use a separate private group if the existing audience is wider. Add the exact build, feedback address, review contact, sign-in instructions if applicable, and **What to Test**. Submit for TestFlight review when requested. | For “submit,” verify **Waiting for Review** or the subsequent review state on that build. For “start testing,” continue through approval and Start Testing or notification as applicable. Verify availability in the group. |
| Invite testers | Use named email invitations for a small private cohort. Enable a public TestFlight link only for an intended shareable audience. | Verify invited addresses or the intended public link and group. Distinguish invitations sent, accepted and installed. |
| Public review | On the App Store version, select the intended processed build and complete its store metadata. Add for Review, then submit the review draft when authorized. | Apple lists the version/build in a submitted public review. Beta approval is a separate state. |
| Public release | Use manual release by default when configuring a new public submission. Honor an explicit automatic release choice and check the existing setting for an update. For manual release, act after approval and when authorized for launch. | Verify the product page and availability in an intended storefront. |

Keep working through processing toward the requested milestone. If processing stalls or a network request times out, check Apple's build uploads, processing messages and the existing group or submission before retrying. Report a rejection or missing owner decision precisely. Never infer a successful upload, review submission or release from a local archive. [External TestFlight testing](https://developer.apple.com/help/app-store-connect/test-a-beta-version/invite-external-testers/) · [Public App Review submission](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app/)


### Listing and handoff

Fit the name, subtitle, description, keywords, category and screenshots to the actual audience. Check the live marketing, support and privacy URLs from a signed-out browser. Review age rating, third-party content rights, encryption answers, privacy disclosures, pricing and territories for this app. Validate any relevant agreements, tax and banking status with the account holder. Leave unresolved declarations open until someone with the necessary evidence can answer them. [Apple App Privacy details](https://developer.apple.com/app-store/app-privacy-details/)

Write reviewer notes as a short hands-on exercise with sample content, working demo credentials if required, and a way to observe success. A metadata correction can often reuse an uploaded build. A binary change needs a new upload and a fresh check of the selected build. Refresh the product brief, illustrated instructions and listing images when the change alters what users see.

Keep a small release record in the project's existing documentation. Date each external status. Use a row per device or destination when builds differ.

| Destination | What the next agent needs |
| --- | --- |
| Source and devices | Source revision or dated snapshot, scheme, version/build, archive location, device/OS, checks passed and checks still open. |
| Website and media | Hosting project reference, preview and public origins, production checks, capture inventory and last verified support/privacy URLs. |
| Apple | Team and bundle identifier, app record, latest uploaded build, selected public build, group and review states, invitation status and release choice. |
| Next action | The next concrete step, owner, dependency and evidence needed to finish. Keep private credentials, real customer data and live access links out of the handoff. |


## Maintain a published product

Start from the version actually available in the affected storefront or beta group. With authorized access, examine crash reports, tester feedback, support cases and compatibility issues. Use the minimum information needed to reproduce the issue. Record its impact, affected version/device/OS, and steps using synthetic data.

For an update, preserve identifiers and storage formats or supply a tested migration. Install the candidate over the previous released build with representative saved records. Exercise the fix, the primary task, and any dependency on a previous link, entitlement or document. If a hosted service also changes, check the old client against the new service through the expected upgrade window.

Choose a release version/build, update user-facing release notes, and recapture the specific screens or instructions that changed. Check the correct artifact and rollout setting in App Store Connect. After the authorized release, verify an actual installation or storefront and check the affected workflow. If a release goes wrong, inspect Apple's active rollout options and prepare a corrective build. For a server regression, evaluate an authorized server rollback and client compatibility separately.

Track operational dependencies with their owner, renewal date, cost basis, and the place to check them. Include the developer membership, domain, hosting, SDKs, support queue and expiring credentials where applicable. Record credential references only. Use existing diagnostics where sufficient. Schedule monitoring or purchases only if requested. At each handoff, identify the next concrete action and what evidence would close it.


## Release record

Date each observation. Extend the project's existing release notes when possible.

| Destination | Version/build or revision | Observed state and evidence | Next step |
| --- | --- | --- | --- |
| Source / archive | | | |
| Simulator / physical device (one row per model and OS) | | | |
| Website / illustrated guide / support / privacy | | | |
| Internal or external TestFlight group | | | |
| Public App Review / storefront | | | |

### Operational handoff

Record outstanding decisions, the owner and the exact success condition. For a launched product, include relevant dependency renewals, cost basis, support owner and authorized diagnostic sources. Link to an access-controlled credential store by reference only. Record scope and audience before posting a public link or sending invitations.


## License

MIT License

Copyright (c) 2026 Rich Washburn

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
