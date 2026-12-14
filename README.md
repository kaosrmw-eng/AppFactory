# AppFactory for iPhone, iPad and Apple Watch

**2.1.0 · Vatican Assassin Edition** · [Rich Washburn](https://www.richwashburn.com) · [MIT](LICENSE)

Drop this repository link and an idea into your coding agent. It checks the tools and devices it can actually use, then asks for the missing launch decisions in one conversation. AppFactory takes one real customer task through a prototype, a tested build, an illustrated website, TestFlight, App Review and release. The same example ties the demo, help, screenshots and store listing together.

**For agents reading this repository** — Start with [the skill entry point](apple-app-delivery/SKILL.md) and follow its linked workflows. If your host can read only one document, use [AppFactory.md](AppFactory.md). Work in the owner’s app project and keep the toolkit separate.

## Choose a download

| How you work | What to use |
| --- | --- |
| Attach a document to a chat | [Download AppFactory.md](https://github.com/kaosrmw-eng/AppFactory/raw/refs/heads/main/AppFactory.md) · [Read online](AppFactory.md) |
| Install a reusable skill in Codex, Claude Code or another compatible agent | [Download apple-app-delivery.zip](https://github.com/kaosrmw-eng/AppFactory/raw/refs/heads/main/apple-app-delivery.zip) · [Installation and optional checks](apple-app-delivery/README.md) |

## Try a full run

> Use https://github.com/kaosrmw-eng/AppFactory for my idea — ____. Check my environment, interview me once and take it through launch. Build and test a real example on my selected devices. Use the app’s artwork and actual screenshots to create the site and illustrated guide. Continue through the steps I authorize and show me what you verified.

**Prefer a form?** Extract the ZIP and open **apple-app-delivery/assets/Start.html** in your browser. Save a partial brief, resume it later or copy it into your agent. The form works offline. Keep the file private. Apple’s private contact details go directly into App Store Connect.

The [opening interview](apple-app-delivery/references/kickoff.md) covers the audience, device matrix, allowed installs, price, data practices, hosting, public contacts, review readiness, budget and release authority. Already have a prototype or a published app? The agent reuses decisions and asks only about gaps.

For an update, try “Use AppFactory to pick up the latest released build, fix ____, test an in-place upgrade and prepare the update for review. Stop before submission.”

## What a full run delivers

1. **One working task.** Identify the person, first useful result and biggest risk. Build the complete interaction and test saving, reopening and recovery where relevant.
2. **A recognizable product.** Carry the app’s name, icon, visual language, real controls and sample content through its [design and launch materials](apple-app-delivery/references/product-and-launch.md).
3. **A companion website.** Choose **Base44**, **OpenAI Sites**, an existing site or another verified provider. A portable build is available when hosting is pending. The site includes a landing page, an illustrated How-to using real test and demo captures, Support and Privacy. Check the [website playbook](apple-app-delivery/references/website-and-guides.md) for the build, publication and mobile checks.
4. **Evidence for review.** Test the release on selected hardware, including Duo display changes, native iPad layouts and paired or independent Watch behavior where applicable. Prepare a [physical-device walkthrough and seven reviewer answers](apple-app-delivery/references/review-demo.md), store screenshots, privacy disclosures, beta instructions and a verified submission record.
5. **Launch and maintenance.** Verify availability, activate the store link, test support, record what shipped and use that record to start the next update.

AppFactory is a playbook for an agent with access to your tools. You supply the project, accounts and decisions. Native builds need a Mac with Xcode. Physical tests need a device. Hosting and distribution use your authorized accounts. A limited chat can still produce a brief, scripts, copy and a handoff. No script here spends money, deploys a site or submits an app.

## Maintain this project

Edit [the skill source](apple-app-delivery/SKILL.md) and its linked files. Run `python3 tools/build.py` to regenerate both downloads, then `python3 tools/build.py --check` and `python3 tools/test.py` with Python 3.9 or newer. For optional form interaction tests with Node.js and jsdom installed, run `node tools/test-form.cjs`. Commit the source and both outputs together. [Changes](apple-app-delivery/CHANGELOG.md)
