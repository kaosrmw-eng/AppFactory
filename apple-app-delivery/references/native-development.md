# Native development and device testing

Read the new project's brief, repository instructions, build scripts and latest release notes. A handoff from another project supplies techniques. The current owner supplies product decisions, accounts, destinations and authority. Resolve what you can from the current project before asking questions.

| Discover | How to check | Decision it enables |
| --- | --- | --- |
| Native project and toolchain | Locate the workspace or project, shared scheme, app target, dependency manager, full Xcode installation, installed SDKs and simulator runtimes. | Use the project's normal build entry point. On a machine without Xcode, use an authorized Mac or macOS CI runner for native work. The web and documentation work can proceed elsewhere. |
| Signing and Apple access | Inspect Release settings for all embedded targets. Verify the intended team in Xcode and the account's access to the app in App Store Connect separately. Check whether an eligible archive or processed build already exists. | Select the correct app, reuse an eligible build, or choose a new build number. Similar display names are common across teams. Match bundle ID, team and version. |
| Test equipment | Inventory physical devices and simulators separately. Record device family, OS, orientation and, where applicable, active display. Ask which physical device the owner intends to update if ambiguous. | Decide which flows need real hardware and which can be automated. |
| Website and domain (when relevant) | Look for the existing host and project configuration. Read the kickoff choice and check the selected host's capabilities. Identify the selected workspace, project or Site ID, preview, production revision, visibility, canonical URL and DNS owner. | Update the intended site. Create one only when the project needs a new site. A working editor session alone establishes no DNS access. |
| Browser and media | Discover the project's browser tests, Playwright or an equivalent browser driver, XCUITest, simulator capture and an image inspector such as Preview or `sips`. | Choose a repeatable capture path and an independent signed-out browser for acceptance tests. |
| Release decisions | Find the product name, supported device families, languages, support destination, business owner, beta audience, and public release preference. Obtain pricing, rights or territory decisions at kickoff for a full run. | Avoid importing another project's brand, contacts, disclosures, pricing or invitation list. |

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


## Make the device plan executable

Create one row per selected target and distinct layout. Include deployment floor, actual model and OS, display or window, scheme, test path, install permission, observed result and capture IDs. Separate simulated, physical and untested. Check the installed SDK, destination list and device capabilities before choosing targets. Use only supported APIs and actual hardware evidence. Never invent a device family or promise support from a nickname.

| Target | Acceptance checks |
| --- | --- |
| iPhone | Smallest supported layout and representative large phone, safe areas, text scaling, keyboard, interruption, rotation where supported and one-handed reach. |
| Duo or multi-display hardware | Confirm which device the owner means. Map the actual available displays and supported postures. Test open, closed and intermediate modes where supported. Change state mid-task. Verify selection, focus, drafts, overlays, media and saved state survive. Label each capture by observed display. If unavailable, exercise adaptable widths and leave hardware behavior unverified. |
| Native iPad | Verify a native interface, multitasking widths, resize during edits, keyboard and pointer, popovers, split navigation, orientation and restored selection. Check tablet assets independently. |
| Apple Watch | Choose independent or companion behavior at kickoff. Use a watchOS scheme and installed watch destinations. Verify signing, entitlements, icons, privacy usage and deployment floor for each target. Test small and large watch layouts, dynamic text, Crown or gestures, suspension, relaunch, reachability and offline behavior. For a companion, test pairing, late delivery, duplicate updates, conflicts and recovery on both ends. For independent use, complete the task with the phone absent. Capture the watch UI separately. |
| Widget or another requested target | Verify extension storage and signing, stale content, deep links and refresh after edits. For other platforms confirm the SDK, distribution path and device evidence before promising a build. |

List destinations for each scheme with `xcodebuild -project "$PROJECT" -scheme "$SCHEME" -showdestinations` or the workspace equivalent. Match a compatible runtime and simulator to each row. The iOS commands below apply to iOS destinations. For Watch use the watch scheme and a compatible pair when required. Install the signed candidate on **each authorized physical device** using Xcode or the supported device tools. Confirm version and runtime behavior there. Avoid uninstalling to fix a signing failure on a personal device. Use a disposable container for clean-install tests. Retest the final candidate after changes and flag any gaps.

## Build and verify a real user journey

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

During the passing run, save the starting screen, each significant action and the result for the illustrated guide. Record the build and test case. Repeat the same task in the physical demo and mark useful frames.

Test interfaces at their actual sizes, including small phones, supported iPad layouts, keyboard or stylus modes, rotation, and alternate displays relevant to the app. Record **installed**, **launched** and **workflow passed** separately for each device. A launch check on a tablet does not establish that its primary workflow passed.
