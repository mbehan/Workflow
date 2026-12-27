# Development and release

Start with how to run the project and one way to check a change. Add review build and release steps when you have them. Link existing instructions where possible. Mark untested commands and unknowns explicitly.

## Run locally

Record prerequisites, setup commands, configuration names, sample data and one working path from a fresh clone. Never include secret values.

## Verify a change

Give the quickest check, full test command and any manual acceptance steps. For iOS specify the scheme, destination, preview and device checks. For a site specify the local server, route and viewport sizes. For services describe isolated test data and migrations.

## Review builds

Record what runs on a push or pull request, where to find the build or preview and how to match it to the commit. Note who gets access and which triggers are approved for unattended work. If there’s no build to distribute, describe how to try the branch locally.

## Release

Identify who authorises a release, the destination, version source and required checks. Record how to build, sign or package, distribute, confirm success and recover from a bad release. Distinguish testing from production. Record the last verified version and date.

### Internal TestFlight builds (delete if unused)

- Does opening or updating a pull request trigger distribution? Record the trigger, internal group and who approves it. If distribution needs approval, get it before triggering the build.
- Which commit, scheme, signing team, bundle ID, version and build number should I check before archiving?
- How do I upload, confirm processing and get the right build onto a tester’s device? What should they try?
- Where do I record the result and how do I stop testing a bad build?

Get explicit approval before distribution. Keep App Store submission separate.
