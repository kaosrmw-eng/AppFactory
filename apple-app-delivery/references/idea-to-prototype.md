# Idea workshop and first prototype

**For exploration or the product part of kickoff.** Listen for a person, a situation and a desired outcome. If the request is “I want an app for rehearsals,” ask for a recent rehearsal where something went wrong. If the answer is “the director keeps losing notes between run-throughs,” offer a first interaction: tap a scene, dictate or type a note, then find it at the next rehearsal. Ask which moment matters most. Defer a cast directory or shared accounts unless another person's participation is essential.

**Test feasibility before choosing tools.** Write the journey in three to five actions. What has to work offline? Does anybody else receive data? Is an Apple-only feature, sensor, accessory, low latency or background behavior essential? Compare the smallest viable implementation options only where the trade-off changes the product. Identify licensing, privacy, review, recurring costs and dependencies that could invalidate the idea. When offline records suffice, local storage is a useful starting point. When collaboration is the promise, prototype both ends early.

**Prerequisites.** Surface costs and missing tools at kickoff. Check access again when needed.

| Milestone | What the owner needs now |
| --- | --- |
| Explore | An example task and a place to keep decisions. A conversation or paper screen flow can establish whether a prototype is worth building. |
| Prototype | A workspace under their control. Use existing source control or create a local repository when appropriate. For native compilation, use a Mac with full Xcode or an authorized macOS runner. Elsewhere, draft a clickable web prototype or screen flow and label its limits. |
| Device | A compatible phone, tablet or watch for hardware behavior. A personal Apple Account can enable limited local device testing. Check signing, pairing and Developer Mode when the owner is ready to install. |
| External beta or store | An eligible Apple Developer Program team and an App Store Connect role with access to the app. Check current regional enrollment terms, membership and distribution eligibility. A login alone does not establish signing or upload rights. |
| Hosted features | Discover the existing host first. Estimate domain, storage, traffic, backend and email costs from expected use. Separate one-time purchases, recurring fees and unknowns. Obtain spending authority before provisioning. |

[Apple membership and access](https://developer.apple.com/help/account/basics/about-your-developer-account)

**Move into implementation.** If the owner wants a build and the first workflow is clear, fill a brief in the project's own docs and proceed. For a new native app, start with the appropriate Xcode app target using SwiftUI or the project's chosen stack, a shared scheme, and only the device families and capabilities in scope. Use a local working identifier for a prototype. Set the owner's final team and unique bundle ID before registering services. Create isolated fixture storage and one realistic sample. Use the actual persistence path for a save/reopen claim. Build and launch the first screen, implement the complete interaction, then test it from a fresh launch. Use a wireframe or stub for an uncertain dependency and identify exactly which behavior is simulated.

**Demo and revise.** Show one screenshot or running interaction and a plain-language result, for example “I recorded a note for Act II, closed the app, and found it under Act II after reopening.” Offer one meaningful iteration, such as faster capture versus easier retrieval. Continue within scope unless a pause was requested. Record what the owner chose, why, and what would demonstrate improvement. When moving toward beta, choose the target audience and one task whose success a tester can describe.
