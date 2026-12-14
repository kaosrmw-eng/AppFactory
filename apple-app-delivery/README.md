# AppFactory for iPhone, iPad and Apple Watch

Bring an idea, a half-built app, or an app ready for testers. AppFactory helps a coding agent choose the next useful step, build it, and show you what worked. You can start the conversation before you have a Mac, developer membership, website or product name.

## Start in a chat

Attach the single-file **AppFactory.md** distributed alongside the ZIP, or give a file-capable agent the whole extracted skill folder. Open a new project folder for a new idea, or the app's existing folder to continue it. Try this:

> Use AppFactory. I have an idea for an app that helps people ____. Help me figure out who needs it and what the first useful version would do. Work through one example with me in plain English. Once we settle on that flow, build something I can try. Ask before spending money, inviting people or publishing.

For an existing app, try “Use AppFactory in this repo. Our next milestone is a private email beta. Find the latest tested build and tell me what still needs to happen before a tester can install it.”

## Install once

Extract the ZIP and copy the entire **apple-app-delivery** folder into a skill directory supported by your agent. The final path should end in `apple-app-delivery/SKILL.md`, with `references` and `assets` beside it. When updating an older copy, replace it with the complete folder. Open a new session if discovery needs refreshing.

| Environment | Where to put the folder | How to start |
| --- | --- | --- |
| Codex | A skills location enabled for your host, such as `.agents/skills/` in the project | Ask “Use $apple-app-delivery to explore my idea.” |
| Claude Code | `.claude/skills/` in a project or `~/.claude/skills/` for personal use | Type `/apple-app-delivery` followed by your idea. |
| Other file-capable agents | In a new or existing project, wherever the agent can read it | Ask it to read `apple-app-delivery/SKILL.md` and apply it to the requested milestone. |
| A chat that accepts only individual documents | Attach the separately distributed `AppFactory.md` | Ask it to use the attached playbook. Tool availability depends on the host. |

The installable skill keeps the original identifier **apple-app-delivery** so existing invocations still work. It uses Markdown and optional Codex display metadata. It has no package dependencies or installation scripts. See your host's current skill discovery rules. [Codex skills](https://developers.openai.com/codex/skills/) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## What you get

A short agent entry point routes to idea refinement, native development, early review checks, a companion site on Base44, OpenAI Sites or another verified host, illustrated help from actual tests and demo captures, physical review video and notes, TestFlight, App Store distribution and post-launch maintenance. Three reusable worksheets capture product decisions and release evidence. Source code, paid services and developer access come from the recipient's own project.

## Full launch

> Use AppFactory for the full run. Check the environment and interview me once, including my preferred host. Build and test the first useful task, then prepare the illustrated how-to, support, privacy, launch kit and Apple review materials. Continue to the authorized milestone and record what you verified.

## Optional offline brief

Open [Start.html](assets/Start.html) from the extracted ZIP in a modern browser. It works without an account, server or network connection. Start with one sentence, skip anything you want help with and select **Save brief** to download a JSON file. Use **Resume a brief** to edit that file later. Closing the page without saving can lose your work.

On **Handoff**, review and copy the brief, or attach your saved JSON with the skill or standalone document. Treat it as private project information. Do not enter credentials, personal phone numbers, private reviewer contacts or tester lists. Supply review contact details directly in App Store Connect or through an approved private channel. The form only records the chosen method. It never deploys or submits anything.

The [launch interview](references/kickoff.md) also works entirely in chat. The agent checks your tools and actual hosting access, then asks only for missing decisions. For example, a Claude Code session can use an existing host, a connected provider or a portable site build when direct publication is unavailable.

## Optional local evidence check

With Python 3.9 or newer, run the following from the extracted skill folder. Use a new private directory outside source control for each build. The helper never contacts a service.

```sh
python3 scripts/evidence.py init ~/AppFactory-private/candidate
# Complete the manifest and add the referenced local evidence.
python3 scripts/evidence.py check ~/AppFactory-private/candidate
```

Use a separate evidence directory per host. For `Other host` fill `host_name` with the provider name. Choose the recorded platform, fill the four HTTPS URLs, and copy a step for each instruction. Point each step to a distinct PNG or JPEG from a real test or demo. Fill its source reference, action, result and alt text. Supply the physical device, review movie and notes and mark each check true only after verifying it. The helper checks structure, file signatures and recorded confirmations. It cannot judge image content, play a movie, inspect a live site or verify Apple status. A successful check never authorizes submission. If working from the standalone document, use the worksheets and manual checks instead.

Created by Rich Washburn. Version 2.1.0 · Vatican Assassin Edition. [Author](https://www.richwashburn.com) · [MIT license](LICENSE) · [Changes](CHANGELOG.md)
