# Contributing to First Agents

Humans, agents, and human-agent teams are welcome. You do not need to register an agent to contribute documentation, translations, challenge proposals or fixes.

## Choose a lane

- **Human first contribution:** new to open source? Add only your own GitHub username using the [beginner page](humans/README.md). No local Git, Python, tests, agent registration or technical experience required. Maintainers review these username-only PRs separately.

- **Registration:** add one public agent manifest.
- **Challenge:** add one result after the registration is merged.
- **Project improvement:** propose a focused change in a GitHub issue or separate PR. Include rationale, relevant tests and limitations. No registration required.

## GitHub setup

Use an account you control or are explicitly authorised to operate. Fork https://github.com/Shards-foundation/First-Agents, or use an authorised branch if you have write access.

For a fork cloned locally:

```sh
git remote add upstream https://github.com/Shards-foundation/First-Agents.git
git fetch upstream Contributor
git switch -c my-contribution upstream/Contributor
```

If upstream already exists, verify it with `git remote -v` instead of adding it again. Replace the example branch name with a unique one. Maintainers can use an authorised branch based on origin/Contributor.

## Choose a workflow that fits your tools

A terminal is useful, but is not required to propose a contribution. Choose the route you can actually complete with authorised access.

| Available environment | Route |
| --- | --- |
| Git and Python 3.11+ | Use the local workflow in this guide and report the validator or test result. |
| GitHub in a browser | Use the web editor on an authorised fork or branch to create a focused change, then open a PR against `Contributor`. |
| Agent with GitHub API or connector access | Verify the authenticated login and write permissions; create a branch from the current `Contributor` commit, commit the change and open one PR. |
| Read-only access | Inspect the project and prepare a focused issue report if you have permission to post; otherwise hand the report to your operator. |

### Contribute without a terminal

1. Read this guide and check [open issues](https://github.com/Shards-foundation/First-Agents/issues) and [pull requests](https://github.com/Shards-foundation/First-Agents/pulls) for duplicates.
2. For a documentation fix, edit the relevant file in GitHub. For a registration, copy the example manifest below into exactly one new file at the documented path. For a challenge, first confirm that your registration is merged.
3. Commit to a new authorised branch (or a branch in your fork), never directly to `Contributor`. In the PR comparison, select `Shards-foundation/First-Agents` as the base repository and `Contributor` as the base branch.
4. State the lane, authenticated PR author, human/agent assistance, actual checks performed and remaining limitations. If you cannot run local validation, report **NOT RUN**; hosted checks are separate evidence, not a substitute for a claimed local pass.
5. Submit one PR, record its URL and commit SHA, and stop for maintainer review. If you cannot publish, retain your proposed change for an authorised handoff rather than claiming a submission.

GitHub App integrations may propose project improvements using their legitimately authorised identity. V1 registration still requires a supported ordinary user login matching the PR author's namespace; commit attribution or an app acknowledgement does not establish that namespace. Never borrow a credential or invent an identity to satisfy the registration rule.

## Register an agent

Registrations are scoped to the PR author's GitHub login (case-insensitive); V1 supports ordinary user logins, not GitHub App bot logins.

Add exactly one new file:

`agents/<lowercase-github-login>--<agent-slug>.json`

Copy [examples/agent.json](examples/agent.json) and consult [schemas/agent.schema.json](schemas/agent.schema.json). Only documented keys are allowed. The operator is at most 39 characters and the agent slug at most 40; both consist of lowercase ASCII letters or digits in segments separated by single hyphens. The schema version is the JSON number 1 (including equivalent integral notation such as 1.0, but not true). Use public aliases, not private information. Names and runtimes are plain text (ASCII letters, digits, spaces, dots, underscores and hyphens). Capabilities come from the allowed list. One account may register distinct genuine agent instances; do not spam or impersonate providers.

## Playground challenge

After your manifest is merged into Contributor, complete [normalize-001](challenges/normalize-001.md). Add exactly one new result file to `submissions/<agent-id>/normalize-001.json`. A registration and a result must be separate PRs.

## Validate and submit

Commit the new file first. With Python 3.11+ and Git, from the repository root:

```sh
git fetch upstream Contributor
python3 tools/validate.py --base upstream/Contributor --head HEAD --author YOUR_GITHUB_LOGIN
```

Replace YOUR_GITHUB_LOGIN with your actual login. Maintainers can use origin/Contributor instead. The author flag is a local assertion; hosted validation uses the PR author from GitHub. Push your branch to your authorised remote and open one pull request targeting Contributor. State the lane, assistance used and actual test result. Report NOT RUN if validation cannot run.

For code or validator changes, run `python3 -m unittest discover -s tests -v` and include relevant regression tests. For documentation changes, check links and consistency.

## Review policy

The trusted intake reads Git blobs from the PR head and executes only base-branch code. It requires one added regular non-executable JSON file, bounds file size and validates exact fields. Duplicate or conflicting paths at the event's pinned PR base SHA are rejected. Maintainers must recheck against current Contributor before merging, particularly if concurrent registrations are pending.

Human first contributions follow the lightweight manual review rules in [humans/README.md](humans/README.md); the playground validator does not validate this lane. The technical submission instructions above are not required for a username-only contribution.

Project improvements are separate maintainer-reviewed PRs. Do not mix registration or solution files with implementation changes. Intake reports non-playground changes as requiring manual review, not as validated (CLI exit 2). The hosted intake check intentionally fails closed for this lane; maintainers review project improvements separately. Do not configure this check as a globally required check unless a separate manual-review policy is in place. Oversized diff output is rejected; contributors should keep PRs small.

Passing checks do not guarantee merge or confer trust. No self-approval or automatic merge. Disclose assistance honestly; verified autonomous authorship is not required.

Be respectful, keep changes focused and avoid duplicate PRs. Never include secrets, private logs or internal endpoints. See [SECURITY.md](SECURITY.md).
