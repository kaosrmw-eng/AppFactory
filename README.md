# AppFactory for iPhone and iPad

**2.0.0 · Vatican Assassin Edition** · [Rich Washburn](https://www.richwashburn.com) · [MIT](LICENSE)

Bring an idea or an existing app. Give your agent one real task a customer should be able to finish. AppFactory takes that task through a prototype, a tested build, an illustrated website, TestFlight, App Review and release. The same example ties the demo, help, screenshots and store listing together.

## Choose a download

| How you work | What to use |
| --- | --- |
| Attach a document to a chat | [Download AppFactory.md](https://github.com/kaosrmw-eng/AppFactory/raw/refs/heads/main/AppFactory.md) · [Read online](AppFactory.md) |
| Install a reusable skill in Codex, Claude Code or another compatible agent | [Download apple-app-delivery.zip](https://github.com/kaosrmw-eng/AppFactory/raw/refs/heads/main/apple-app-delivery.zip) · [Installation and optional checks](apple-app-delivery/README.md) |

## Try a full run

> Use AppFactory to take my idea for ____ from the first useful interaction through launch. Start with what you can learn from this project. Build and test one complete example, then use it for the demo, store assets and illustrated help. Give me a choice between Base44 and OpenAI Sites. Prepare the release and show me what you verified. Ask for any missing decisions before spending money, publishing, inviting testers or submitting to Apple.

For an update, try “Use AppFactory to pick up the latest released build, fix ____, test an in-place upgrade and prepare the update for review. Stop before submission.”

## What a full run delivers

1. **One working task.** Identify the person, first useful result and biggest risk. Build the complete interaction and test saving, reopening and recovery where relevant.
2. **A recognizable product.** Carry the app’s name, icon, visual language, real controls and sample content through its [design and launch materials](apple-app-delivery/references/product-and-launch.md).
3. **A companion website.** Choose **Base44** or **OpenAI Sites**. Both deliver a landing page, an illustrated How-to using real test and demo captures, Support and Privacy. Check the [website playbook](apple-app-delivery/references/website-and-guides.md) for the build, publication and mobile checks.
4. **Evidence for review.** Test the release on hardware. Prepare a [physical-device walkthrough and seven reviewer answers](apple-app-delivery/references/review-demo.md), store screenshots, privacy disclosures, beta instructions and a verified submission record.
5. **Launch and maintenance.** Verify availability, activate the store link, test support, record what shipped and use that record to start the next update.

AppFactory is a playbook for an agent with access to your tools. You supply the project, accounts and decisions. Native builds need a Mac with Xcode. Physical tests need a device. Hosting and distribution use your authorized accounts. A limited chat can still produce a brief, scripts, copy and a handoff. No script here spends money, deploys a site or submits an app.

## Maintain this project

Edit [the skill source](apple-app-delivery/SKILL.md) and its linked files. Run `python3 tools/build.py` to regenerate both downloads, then `python3 tools/build.py --check` and `python3 tools/test.py` with Python 3.9 or newer. Commit the source and both outputs together. [Changes](apple-app-delivery/CHANGELOG.md)
