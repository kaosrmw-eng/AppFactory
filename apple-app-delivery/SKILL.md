---
name: apple-app-delivery
description: Use AppFactory to develop an iPhone, iPad or Apple Watch app from a rough idea, iterate on a working prototype, or resume an existing app at device testing, a companion website, illustrated help, TestFlight, App Store release, or maintenance.
license: MIT
metadata:
  author: Rich Washburn
  website: https://www.richwashburn.com
  version: "2.1.0"
  updated: "2026-12-13"
  compatibility: Idea work is tool-independent. Native builds need full Xcode on an accessible Mac. Distribution needs an authorized Apple Developer team and App Store Connect role.
---

# AppFactory for iPhone, iPad and Apple Watch

Meet the owner at their current milestone. Speak in terms of what people can do with the product. Use the owner's tools, accounts, brand and budget. The author's metadata identifies the skill creator and belongs only to this package.

## Full run or a single milestone

For a full run, carry the product through all six phases below. Do the work available in this environment. Give the owner a result they can try at each meaningful change. Avoid a new approval request for every phase. For a narrower goal, start at the relevant phase and stop at the requested destination.

Keep one dated [release record](assets/release-record.md) with scope, decisions, evidence and next actions. On resume, check real files, installed builds, hosted revisions and Apple status before repeating a write. If a permission prompt expired, check what actually landed. Retry only the missing authorized action with a fresh request. An expired prompt supplies no new authority.

## Start the conversation

- **An idea or full run.** Start with [the launch interview](references/kickoff.md). Inspect available tools first. In one pass settle the task, devices, price, data, website provider, private review contact route and how far to go. Accept a partial brief. Offer recommendations for missing choices and keep working within scope.
- **Exploration only.** Ask what happened the last time someone needed this. Sketch the first interaction and use the idea workshop. Leave distribution questions for a launch request.
- **An existing project or named milestone.** Inspect the entry point, current behavior, latest build and handoff. Ask only for decisions that affect the requested work. Preserve app identity, user data, existing URLs and working features.

## Move from conversation to working software

1. **Define the smallest useful result.** Capture the user, their real task, the outcome, the first version and what can wait. Compare native, web and hybrid options when the choice is open. Identify the riskiest assumption and a cheap way to test it. When payment, identity, data collection or essential hardware shapes the design, run the applicable review preflight rows now. Use the [idea workshop](references/idea-to-prototype.md) and the [product brief](assets/product-brief.md) as needed.
2. **Build one complete path.** Apply [product design and launch materials](references/product-and-launch.md) to the first interaction, icon, accessibility and copy. When implementation is in scope, scaffold or reuse the project, build the path through its normal UI, then show it working with sample data. For Apple builds, use [native development and device testing](references/native-development.md). If only brainstorming was requested, stop at the agreed concept or prototype brief.
3. **Test and refine.** Run the first example, inspect the screens at actual size and fix friction. Replay the task after each change. Show the owner a short task to try and keep going unless they asked for a checkpoint. Turn feedback into an acceptance check. For a learning app follow the [playable mission workflow](references/learning.md).
4. **Prepare for other people.** Screen the chosen design using [review preflight](references/review-preflight.md) before committing to accounts, payments, sensitive data or essential hardware. Use the [capture worksheet](assets/capture-plan.md) for real images from tests and the physical demo. For a full launch, use the host selected at kickoff (Base44, OpenAI Sites or a verified alternative) and follow the [website and illustrated guide playbook](references/website-and-guides.md). Deliver Home, illustrated How-to, Support and Privacy. Verify public access, real contact, accurate data practices and every illustrated step. Use one example across help, launch assets, beta and store screenshots.
5. **Distribute to the requested audience.** Follow [Apple distribution](references/apple-distribution.md). Before Add for Review on every public submission, run the [physical-device demo and seven-answer workflow](references/review-demo.md). Keep private reviewer materials separate from public assets. Track device builds, internal testing, external review, invitations, public review and public availability independently. Default a new store submission to manual release unless the owner chooses automatic release.
6. **Operate and hand off.** Use the [maintenance playbook](references/maintenance.md) and adapt the [release record](assets/release-record.md) to the project's existing docs. After release, verify the storefront, activate the download links and retest the site and main task. Report exact build, destination, observed result and outstanding decision. Keep the next agent's starting point current.

## Optional evidence check for the installed package

When available, use the [offline checker instructions](README.md) to catch missing evidence before the final handoff. Keep the private manifest outside the public project. Complete the manual checks even when the helper passes.

## Authority follows the project

| Action | How to proceed |
| --- | --- |
| Local, reversible work within scope | Inspect the project, edit code, run tests, prepare fixtures, draft assets and metadata, and verify locally. For a shared branch or device, preserve existing work. |
| External commitments | Check the owner's existing authorization for the exact account, action, audience and cost. Get a decision when scope is missing for purchases, new paid infrastructure, device registration, domain/DNS changes, deployment, binary uploads, invitations, review submission or public release. Carry clear prior authorization forward. |
| Owner-only or sensitive decisions | Keep passwords, signing keys and tokens in approved stores. Have the owner enter passcodes and handle binding agreements or attestations requiring their authority. Record unknown privacy or rights answers for the responsible person. Use project-scoped synthetic data for demos. |
| Recovery | On a timeout, inspect the remote state before retrying a mutation. Preserve production data and security settings. Resolve an ambiguous account, destructive operation or scope change with the owner before acting. Continue independent local work while waiting. |

If the environment lacks a capability, say exactly which milestone is affected and perform the useful work that is available. An entire project does not need to wait for a domain, a developer membership or a connected phone.
