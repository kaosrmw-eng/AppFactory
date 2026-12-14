# Record the App Review demo before submission

**AppFactory preparation standard for public App Review · iPhone, iPad and Apple Watch**

Use this playbook for every new app and update. Prepare the video and written answers while the release build is processing. Attach them to the app version **before selecting Add for Review**. AppFactory includes this proactively. Apple’s specific instructions and current submission controls govern what it accepts. If physical capture is blocked, prepare the script and notes, document the gap and continue independent work. Apple can still ask for more information.

Work through the steps yourself. Ask the owner only for missing access, an unlock, a physical action, or a decision you cannot resolve from the project. Follow the owner's current authorization for device installation, microphone use, uploading, submission and release. If asked only to prepare materials, stop at the requested staging point.

**Deliver three things**

- A short, verified video named `AppName-1.2-34-iPhone-Model.mp4`, using the actual app, version, build and device.
- Completed private **App Review Information → Notes** using the seven answers below, plus any required demo access.
- A release record identifying the exact build, recording, test result, attachment and observed Apple status. Keep credentials and private links out of this record.

## 1. Choose what Apple needs to see

Read the existing review correspondence, the app's description, and the release changes. Match any explicit request for a particular device, OS, recording format, sequence or delivery method. For a first submission, pick the task a customer bought the app to do. For an update, include the changed behavior in the same task.

| Situation | What to record |
| --- | --- |
| Watch or paired experience | Show the actual watch, readable at review size. Demonstrate independent operation or both ends of a paired action, including the visible result. Use a permitted external camera if direct recording is unavailable. Keep faces and unrelated notifications out of frame. |
| Ordinary iPhone or iPad app | The shipping experience on physical hardware. Show launch, real input, the key action and a result the reviewer can verify. |
| Required external hardware | Film the physical Apple device and accessory together with another camera. Show pairing, interaction and the resulting hardware response. A screen recording alone is insufficient for this case. |
| Browser viewer, second device or live service | Show both endpoints. Make one distinctive change on the sender, show it arriving, then show what happens when the session ends. |
| Login or different roles | Demonstrate access with dedicated test accounts. Show registration, login, role changes and account deletion where applicable. Use a disposable account for deletion and keep the review login working. |
| Shared user content | Show who can see or post content, and applicable moderation, reporting and blocking controls. Describe actual limitations accurately. |
| Paid features | Show how to reach the purchase screen, unlock the feature and restore purchases where applicable. Use test purchases. For an upfront price, explain what the download includes. |
| Camera, microphone, location, AI or special permissions | Show the relevant consent and what the feature produces. Explain what stays on the device, what leaves it, and which services receive it. |

Apple's [complete review instructions](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/) explain special access and hardware requirements. Read [Guideline 2.1](https://developer.apple.com/app-store/review/guidelines/#app-completeness) and any questions specific to the app.

## 2. Verify the build and set up a clean take

1. Match the app name, team, bundle ID, version and build to the intended App Store Connect record. Prefer the exact processed build installed through TestFlight. For a locally signed Release build, verify the same release source, configuration, features and version/build. Record how it was installed. Use TestFlight when distribution entitlements or store behavior matter.
2. Use a physical device on a supported OS. Follow any public-OS requirement Apple specifies. Record model, OS version and beta status accurately. A simulator is useful for rehearsal.
3. Create sample content that makes the result obvious. Use fictional people, sample files and a dedicated test workspace. Protect existing notebooks and customer data. Avoid resetting the owner's phone, permissions, app container or saved links.
4. Keep the device awake, choose a stable orientation and silence notifications with the owner's permission. Use a clean Home Screen page. Hide personal widgets, email, other apps, real QR codes, invitation tokens, passwords and one-time codes. Keep a second viewer signed out unless the product requires login.
5. Rehearse once. Verify the service, sample inputs, reviewer account and any required accessory. If a first-use prompt matters, use a fresh test device or supported test setup. If permission was already granted, describe the first-use step in Notes.

On a Mac, use the full Xcode installation. Adjust the path if necessary. Use the connected device's own identifier locally.

```bash
export DEVELOPER_DIR="/Applications/Xcode.app/Contents/Developer"
xcrun devicectl list devices
DEVICE="REPLACE_WITH_PHYSICAL_DEVICE_ID"
BUNDLE="com.example.product"
xcrun devicectl device info lockState --device "$DEVICE"
xcrun devicectl device info apps --device "$DEVICE" --bundle-id "$BUNDLE"
```

If an archive is available, compare its identity with the device and Apple record.

```bash
ARCHIVE="/absolute/path/to/Product.xcarchive"
plutil -extract ApplicationProperties json -o - "$ARCHIVE/Info.plist"
```

## 3. Write a five-shot script

Aim for roughly 60–120 seconds as a working target. Use enough time to cover the task and any explicit reviewer requests. Pause briefly on important controls and hold the result for several seconds.

| Shot | What the reviewer should see |
| --- | --- |
| Launch | Start on the Home Screen or App Library. Tap the real app icon and let the opening screen settle. |
| Setup | Show the minimum required configuration, sample input, permissions and access. |
| Core task | Complete one ordinary workflow with visible gestures and clear state changes. |
| Proof | Show the actual output, receiver, saved entry, exported file or hardware response. Include the new feature in updates. |
| Finish | Stop sharing, disconnect, save or reopen the result. Leave the final state visible. |

**Example for a live drawing app.** Draw a red triangle, zoom out, add a line outside the original area and start sharing. Open the invitation privately in a browser. Record one sentence, pause, say a distinctive phrase, resume and record a second sentence. Stop audio, add a highlight while the viewer is still connected, then end sharing. Verify that the viewer returns to standby. Open the handout and check that both sentences and the final highlight appear while the paused phrase is absent. Use only sample speech. A silent review video can show the recording controls and transcript while keeping room audio private.

Mark the timestamps that match the guide steps. Export only clean, approved frames for public use. Keep the full review movie, reviewer notes and raw test bundle private.

## 4. Capture the walkthrough

Choose the simplest method that proves the workflow. For required hardware, use the external camera method in section 1.

### A. Built-in recording on a physical device

1. Open Control Center, add **Screen Recording** if needed, then press and hold its control to check the microphone setting. Leave narration off unless it helps review. When the app records audio, rehearse to check for microphone conflicts.
2. Start recording, wait through the countdown, dismiss Control Center, then launch the app from the clean Home Screen.
3. Follow the script and stop recording. Open the result in Photos. Transfer the original to the Mac using AirDrop or a wired import. If the owner must operate the device, give them the exact five actions first and take over editing as soon as the recording is available.

[Apple’s iPhone and iPad recording instructions](https://support.apple.com/en-us/102653)

### B. Wired QuickTime capture on a Mac

1. Connect and unlock the iPhone or iPad. Have the owner handle Trust and passcode prompts on the device.
2. In QuickTime Player choose **File → New Movie Recording**. Open the options beside Record and select the connected iPhone or iPad as the camera. Confirm the preview shows the device screen. Check the selected audio source before recording.
3. Record the script, stop, save the original movie, then export the review copy. If the app needs the microphone, verify that the app captured its own audio.

[Apple’s QuickTime capture instructions](https://support.apple.com/en-gb/guide/quicktime-player/qtp356b55534/mac)

### C. Repeatable Xcode UI test on a physical device

Use this route when the agent can operate the Mac and the project has a working UI test target. Xcode may install a locally signed copy and a test runner. Use a dedicated test device or confirm that replacing the installed copy is authorized. To film the exact installed TestFlight binary, use method A or B.

1. Build a short XCUITest in a temporary project copy or the existing UI test target. Use the app's actual controls. Launch normally, assert the sample workspace is selected, wait for the expected UI after each action and verify the result. Avoid test-only shortcuts that change the customer experience. Keep live sessions and recording cleanup in a teardown path.
2. In the scheme or test plan, enable **Screen Recording** for UI tests and retain system attachments **Always**. The default can discard the movie after a successful run. If using command-line tools, the example below changes only a generated test configuration, preserving the project's scheme.
3. Use a new output directory for every take. Replace the project, shared scheme and test identifier. Substitute `-workspace Product.xcworkspace` for `-project` when appropriate. Run from the project root in the same shell as the device check.

**Starter for the UI test target.** Replace the example labels, actions and assertions with the actual app's workflow. Use accessibility identifiers from the source or inspect the UI hierarchy. Avoid matching the first item in a list of real user records. If the project has no UI test target, use QuickTime or create a temporary UI testing target in the project copy.

```swift
import XCTest

final class ReviewDemo: XCTestCase {
    func testRecordLesson() {
        continueAfterFailure = false
        let app = XCUIApplication()
        app.launch()
        let create = app.buttons["New sample"]
        XCTAssertTrue(create.waitForExistence(timeout: 10))
        create.tap()
        let title = app.textFields["Title"]
        XCTAssertTrue(title.waitForExistence(timeout: 5))
        title.tap()
        title.typeText("Workshop example")
        app.buttons["Save"].tap()
        let result = app.staticTexts["Workshop example"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        Thread.sleep(forTimeInterval: 3)  // Hold the verified result for the reviewer.
    }
}
```

**Build the test bundle.** Keep the class and method in `TEST_ID` aligned with the Swift test you created.

```bash
PROJECT="Product.xcodeproj"
SCHEME="Product"
TEST_ID="ProductUITests/ReviewDemo/testRecordLesson"
TAKE="$(mktemp -d "${TMPDIR:-/tmp}/app-review.XXXXXX")"
echo "$TAKE"
xcrun xcodebuild -project "$PROJECT" -scheme "$SCHEME" \
  -configuration Release -destination "id=$DEVICE" \
  -derivedDataPath "$TAKE/dd" build-for-testing
```

Continue only after the build succeeds. The following Python 3 snippet locates the generated configuration, retains recordings for successful tests and writes a sibling copy so relative product paths still resolve.

```bash
python3 - "$TAKE" <<'PY'
from pathlib import Path
import plistlib, sys

root = Path(sys.argv[1])
products = root / "dd/Build/Products"
runs = list(products.glob("*.xctestrun"))
if len(runs) != 1:
    raise SystemExit(f"Expected one fresh test configuration, found {runs}")
config = plistlib.loads(runs[0].read_bytes())
if "TestConfigurations" in config:
    targets = [t for c in config["TestConfigurations"] for t in c["TestTargets"]]
else:
    targets = [v for k, v in config.items() if not k.startswith("__") and isinstance(v, dict)]
ui_tests = [t for t in targets if t.get("IsUITestBundle") or "UITargetAppPath" in t]
if not ui_tests:
    raise SystemExit("Check the scheme and UI test target in Xcode.")
for target in ui_tests:
    target["PreferredScreenCaptureFormat"] = "screenRecording"
    target["SystemAttachmentLifetime"] = "keepAlways"
(products / "ReviewCapture.xctestrun").write_bytes(plistlib.dumps(config))
PY
```

Run just the demonstration test. Unlock the phone if prompted. Have the owner enter any XCTest authorization passcode directly on the device.

```bash
xcrun xcodebuild -xctestrun "$TAKE/dd/Build/Products/ReviewCapture.xctestrun" \
  -destination "id=$DEVICE" -parallel-testing-enabled NO \
  -only-testing:"$TEST_ID" -resultBundlePath "$TAKE/Demo.xcresult" \
  test-without-building
xcrun xcresulttool export attachments --path "$TAKE/Demo.xcresult" \
  --output-path "$TAKE/attachments"
find "$TAKE/attachments" -type f \( -iname '*.mp4' -o -iname '*.mov' \) -print
```

Check the test result, exported manifest and movie. XCTest may capture only the app window. If Apple asks to see launch and the recording omits it, use the wired or built-in method. If automation times out, check the unlocked device for a passcode prompt, Developer Mode, pairing and the selected Xcode. If a successful test yields no movie, inspect the capture and attachment settings, then rerun with a fresh take directory.

### Two-screen demonstration

Start the receiver capture before the first shared action. Capture only the browser content or the receiver window. Use a temporary invitation and exclude the address bar, pasteboard contents and access codes. If automating, start the receiver from a test cue and save timestamps for both recordings. Synchronize on a visible change, such as a distinctive stroke. Show both screens side by side during the interaction, label them **Presenter** and **Viewer**, and return to the app full size for the final result. Check that the two views show the same session and the actual response delay.

## 5. Export and inspect the file

Preserve the original privately. Trim setup chatter, dead time and unrelated screens. Keep required steps, disclosures, permission decisions and real results visible. Use a lowercase `.mp4` extension, H.264 video, compatible pixel format and AAC when audio is needed. These are practical export defaults. Check the current upload control for any restrictions.

With FFmpeg installed, the following command creates a silent review copy from a clean take. Change the example names. To keep approved, necessary audio, replace `-an` with `-map '0:a:0?' -c:a aac -b:a 128k`. If the source has private audio, use the silent version.

```bash
SOURCE="/absolute/path/to/clean-take.mov"
OUTPUT="Product-1.2-34-iPhone-Model.mp4"
ffmpeg -n -i "$SOURCE" -map 0:v:0 -an \
  -vf "scale='min(1920,iw)':'min(1920,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1,fps=30" \
  -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -movflags +faststart "$OUTPUT"
ffprobe -v error -show_entries stream=codec_name,width,height,duration:format=size "$OUTPUT"
ffmpeg -v error -xerror -i "$OUTPUT" -f null -
```

- Play the **entire exported file**. Check orientation, legibility, timing, audio, personal information and the final result. If important text is too small, show the relevant screen full size. If the file is too large, shorten idle sections or reduce the dimensions and verify again.
- Confirm the filename, the demonstrated UI and the Notes match the selected build. If the build changes, rerun the affected workflow and refresh the video and notes. Never relabel footage from an older build.
- Keep only the verified review copy and a concise record in the project's release folder. Store raw recordings and test bundles privately because they can contain screenshots and logs.

## 6. Complete the private review notes

Adapt the following text. Replace every placeholder, remove drafting instructions and keep the result within Apple's displayed character limit. If a reviewer sent numbered questions, follow their order and answer every item. Do not invent capabilities, service policies, prices, rights or regional availability.

```text
1. Demonstration
Attached is [filename], [duration], recorded on a physical [model, OS] running [app, version, build]. It shows [start → task → visible outcome]. [Useful timestamps for the main feature and result.]

2. Purpose and audience
[Who uses it, what problem it solves and one concrete example.]

3. Setup and access
[Exact taps from launch to the first result. Include sample inputs, permissions, hardware and any second-device steps. Explain how to reset or stop the demo.] [State whether sign-in is required and where the demo account is provided.] [Explain relevant account and user-content controls.]

4. Services and data
[Name third-party services and what they receive. Explain local processing, storage, optional transfers and deletion where relevant.]

5. Regions
[Explain differences by storefront, language or region, or confirm consistent behavior if verified.]

6. Industry and rights
[Describe regulated activity, third-party content and applicable permissions. Identify supporting documents where relevant.]

7. Purchases
[Explain what is free, what the upfront purchase includes, any subscriptions or in-app purchases, and how to reach paid features and restore eligible purchases.]
```

Use Apple's dedicated sign-in fields for a working, non-expiring demo account when required. Verify access from a clean session and keep the backend available during review. Keep owner credentials out of demo materials. If a feature needs a special environment, give reproducible instructions and provide any required resources. [Apple’s review information fields](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/)

## 7. Attach before submitting

1. In **App Store Connect → Apps → [app] → Distribution**, open the intended platform and version. Verify the selected processed build. Check the review contact information.
2. In **App Review Information**, paste the seven answers into **Notes** and upload the MP4 under **Attachment**. These are private reviewer materials. The public **App Previews and Screenshots** area serves a different audience. [Apple’s review details reference](https://developer.apple.com/documentation/appstoreconnectapi/app-store-review-details)
3. Wait for the filename to replace any upload or processing message. Save where available. Reload and verify the attachment, notes, selected build and release setting. If another document is already attached, preserve it and confirm how to supply both. If Apple allows a video link, use an owner-approved URL accessible without sign-in, test it signed out and keep it active through review.
4. If a draft already has the wrong build, remove the item from the **unsubmitted draft** if necessary, reopen that same version, detach the old selection, select the correct processed build and replace stale evidence. If review is already underway, check its status and the owner's instructions before withdrawing anything.
5. When authorized, choose **Add for Review**, inspect the draft's version and build, then **Submit for Review**. Verify Apple's confirmation and **Waiting for Review** or a later review state. **Ready for Review** means submission is still pending. Preserve the agreed release setting. [Apple’s submission steps](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app/)
6. If Apple has already requested information, update the version's saved Notes and attachment and answer the review thread as requested. Include the recording there too when requested. Verify the reply and resubmission separately.

## Final handoff

Report the app, version/build, device/OS, video path, tests passed, remaining limitations, saved attachment name, direct App Store Connect link and observed status. State whether release is manual or automatic. If access blocked a step, give the owner the verified MP4, paste-ready Notes and the exact remaining action.
