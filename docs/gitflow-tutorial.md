# Gitflow Tutorial

This guide explains a robust but simple Gitflow process for teams that want clear release branches, safe hotfixes, and readable history without making everyday work complicated.

Gitflow is best for projects with planned releases, production hotfixes, or versioned artifacts. If the project deploys many times per day from `main`, a simpler GitHub Flow or trunk-based workflow may be a better fit. For this repository, the rule is:

- `main` or `master` is production-ready.
- `develop` is the integration branch.
- All work happens on short-lived supporting branches.
- Merges, pushes, and pull requests happen only when explicitly requested.

## The Big Picture

```mermaid
flowchart TD
    A["Start with stable production code"] --> B["main or master"]
    B --> C["Create develop"]
    C --> D["Create feature branches from develop"]
    D --> E["Merge finished features into develop"]
    E --> F["Create release branch from develop"]
    F --> G["Fix release issues only"]
    G --> H["Merge release into main"]
    H --> I["Tag the production release"]
    I --> J["Merge release back into develop"]
    B --> K["Create hotfix branch from main"]
    K --> L["Fix critical production issue"]
    L --> M["Merge hotfix into main"]
    M --> N["Tag patch release"]
    N --> O["Merge hotfix into develop"]
```

## Branch Structure

Gitflow uses long-lived main branches and short-lived supporting branches.

```mermaid
flowchart LR
    Main["main or master<br/>production-ready releases"]
    Develop["develop<br/>integration branch"]
    Feature["feature/*<br/>new work"]
    Release["release/*<br/>release preparation"]
    Hotfix["hotfix/*<br/>urgent production fixes"]

    Develop --> Feature
    Feature --> Develop
    Develop --> Release
    Release --> Main
    Release --> Develop
    Main --> Hotfix
    Hotfix --> Main
    Hotfix --> Develop
```

### Main Branches

`main` or `master` contains production-ready code only. Every commit on this branch should represent something that could be released or has already been released.

`develop` collects completed feature work before the next release. It should be stable enough for integration testing, but it may contain changes that are not in production yet.

### Supporting Branches

`feature/*` branches are for new work. They start from `develop` and merge back into `develop`.

`release/*` branches are for preparing a production release. They start from `develop`, receive only release-focused fixes, then merge into both `main` and `develop`.

`hotfix/*` branches are for urgent production fixes. They start from `main` or `master`, then merge back into both production and integration branches.

## Branch Naming

Use short, descriptive branch names.

```text
feature/add-user-dashboard
feature/import-csv-files
release/v1.4.0
hotfix/login-timeout
hotfix/payment-validation
```

Avoid vague names:

```text
feature/stuff
feature/fixes
hotfix/bug
```

## One-Time Setup

If the repository only has `main`, create `develop` once from the latest production branch.

```bash
git checkout main
git pull origin main
git checkout -b develop
git push -u origin develop
```

After this, day-to-day feature work should start from `develop`.

## Starting New Feature Work

Feature branches start from `develop`.

```mermaid
flowchart TD
    A["Need to build a feature"] --> B["Checkout develop"]
    B --> C["Pull latest develop"]
    C --> D["Create feature branch"]
    D --> E["Make small focused commits"]
    E --> F["Run validation"]
    F --> G["Merge into develop when approved"]
```

Example:

```bash
git checkout develop
git pull origin develop
git checkout -b feature/add-course-search
```

Make changes and commit with a Conventional Commit message:

```bash
git status
git add app/search.py tests/test_search.py
git commit -m "feat(search): add course search"
```

Keep feature branches short-lived. A good feature branch is small enough to review quickly and merge without painful conflicts.

## Working on a Feature Branch

Before each coding session, confirm the branch and sync with the integration branch.

```bash
git branch --show-current
git fetch origin
git merge origin/develop
```

If your team prefers rebasing local-only branches, this can keep feature history linear:

```bash
git fetch origin
git rebase origin/develop
```

Do not rebase a branch that other people are using unless the team explicitly agrees.

## Finishing a Feature

Before merging a feature, make sure it is complete, tested, and reviewable.

```bash
git status
pytest
```

Then merge it into `develop` using a no-fast-forward merge when the user or maintainer explicitly asks for the merge.

```bash
git checkout develop
git pull origin develop
git merge --no-ff feature/add-course-search
git branch -d feature/add-course-search
```

Why `--no-ff`? It preserves the fact that the feature branch existed and groups related commits together in history.

```mermaid
flowchart LR
    A["develop before feature"] --> B["feature commit 1"]
    B --> C["feature commit 2"]
    C --> D["merge commit on develop"]
    A --> D
```

## Creating a Release Branch

Create a release branch when `develop` has the features intended for the next production release.

```mermaid
flowchart TD
    A["develop has planned release scope"] --> B["Create release branch"]
    B --> C["Only bug fixes, docs, version updates"]
    C --> D["Final validation"]
    D --> E["Merge release into main"]
    E --> F["Tag release"]
    F --> G["Merge release back into develop"]
```

Example:

```bash
git checkout develop
git pull origin develop
git checkout -b release/v1.4.0
```

Allowed release branch changes:

- Fix bugs found during release testing.
- Update version numbers.
- Update release notes or documentation.
- Adjust deployment metadata.

Avoid new product features on release branches. New feature work should wait for another feature branch from `develop`.

## Finishing a Release

When the release branch is ready, merge it into `main` and tag the release.

```bash
git checkout main
git pull origin main
git merge --no-ff release/v1.4.0
git tag -a v1.4.0 -m "Release v1.4.0"
```

Then merge the same release branch back into `develop` so release fixes are not lost.

```bash
git checkout develop
git pull origin develop
git merge --no-ff release/v1.4.0
git branch -d release/v1.4.0
```

If the repository uses pull requests, the same flow should happen through protected branch PRs rather than direct local merges.

## Creating a Hotfix

Hotfixes are for urgent production issues only.

```mermaid
flowchart TD
    A["Critical issue found in production"] --> B["Checkout main"]
    B --> C["Pull latest main"]
    C --> D["Create hotfix branch"]
    D --> E["Fix only the production issue"]
    E --> F["Validate the fix"]
    F --> G["Merge into main"]
    G --> H["Tag patch release"]
    H --> I["Merge into develop or active release branch"]
```

Example:

```bash
git checkout main
git pull origin main
git checkout -b hotfix/login-timeout
```

Make the smallest safe fix:

```bash
git add app/auth.py tests/test_auth.py
git commit -m "fix(auth): prevent login timeout loop"
```

Avoid unrelated cleanup in a hotfix. The goal is to restore production quickly with minimal risk.

## Finishing a Hotfix

Merge the hotfix into production first.

```bash
git checkout main
git pull origin main
git merge --no-ff hotfix/login-timeout
git tag -a v1.4.1 -m "Hotfix v1.4.1"
```

Then merge it back into `develop`.

```bash
git checkout develop
git pull origin develop
git merge --no-ff hotfix/login-timeout
git branch -d hotfix/login-timeout
```

If a `release/*` branch is active, merge the hotfix into that release branch too, or into the release branch instead of `develop` if your team wants the release branch to carry it back later.

## Commit Message Rules

Use Conventional Commits:

```text
type(scope): description
```

Common types:

- `feat`: New user-facing or developer-facing capability.
- `fix`: Bug fix.
- `docs`: Documentation-only change.
- `style`: Formatting or style-only change.
- `refactor`: Code restructuring without feature or bug behavior change.
- `perf`: Performance improvement.
- `test`: Test-only change.
- `chore`: Maintenance work.

Simple examples:

```text
feat(auth): add password reset flow
fix(api): handle missing course id
docs(git): add gitflow tutorial
test(search): cover empty query results
chore(deps): update lockfile
```

For breaking changes, use `!` or a `BREAKING CHANGE:` footer.

```text
feat(api)!: require token authentication
```

```text
feat(api): require token authentication

BREAKING CHANGE: anonymous API requests are no longer accepted.
```

## Merge Strategy

Use `--no-ff` for feature, release, and hotfix merges when you want branch history to remain visible.

```bash
git merge --no-ff feature/add-course-search
```

Avoid squash merges into `main` unless the team intentionally chooses a squash-based history. Squashing can be useful in GitHub Flow, but classic Gitflow values merge commits because they preserve the shape of feature, release, and hotfix branches.

```mermaid
flowchart TD
    A["Ready to merge?"] --> B{"Target branch?"}
    B -->|"develop"| C["Feature merge allowed after validation"]
    B -->|"main or master"| D{"Release or hotfix?"}
    D -->|"yes"| E["Use no-fast-forward merge and tag release"]
    D -->|"no"| F["Stop: features do not merge directly to production"]
    C --> G["Delete branch after merge"]
    E --> G
```

## Pull Request Best Practices

Even when using Gitflow, pull requests are still useful.

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant CI as CI
    participant Reviewer as Reviewer
    participant Repo as Repository

    Dev->>Repo: Push feature branch
    Dev->>Repo: Open pull request to develop
    Repo->>CI: Run tests and checks
    CI-->>Repo: Report pass or fail
    Reviewer->>Repo: Review changes
    Reviewer-->>Dev: Approve or request changes
    Dev->>Repo: Merge only after approval and passing checks
```

Recommended PR rules:

- Require at least one approval for protected branches.
- Require CI to pass before merging.
- Keep PRs small and focused.
- Link issues or tickets in branch names or PR descriptions.
- Delete supporting branches after merge.

## Local Validation Checklist

Before asking for a merge or commit, run the checks that match the project.

```bash
git status
git diff
pytest
npm test
npm run lint
npm run typecheck
```

Not every project has all of these commands. Use the project-specific commands in `README.md`, `pyproject.toml`, `package.json`, or CI configuration.

## Common Scenarios

### Scenario 1: Add a Small Feature

```bash
git checkout develop
git pull origin develop
git checkout -b feature/add-profile-page

# edit files
pytest

git add app/profile.py tests/test_profile.py
git commit -m "feat(profile): add profile page"
```

Finish when approved:

```bash
git checkout develop
git merge --no-ff feature/add-profile-page
git branch -d feature/add-profile-page
```

### Scenario 2: Prepare a Release

```bash
git checkout develop
git pull origin develop
git checkout -b release/v2.0.0

# update version and release notes
git add VERSION CHANGELOG.md
git commit -m "chore(release): prepare v2.0.0"
```

Finish when approved:

```bash
git checkout main
git merge --no-ff release/v2.0.0
git tag -a v2.0.0 -m "Release v2.0.0"

git checkout develop
git merge --no-ff release/v2.0.0
git branch -d release/v2.0.0
```

### Scenario 3: Fix Production Quickly

```bash
git checkout main
git pull origin main
git checkout -b hotfix/payment-validation

# edit files
pytest

git add app/payments.py tests/test_payments.py
git commit -m "fix(payment): reject expired cards"
```

Finish when approved:

```bash
git checkout main
git merge --no-ff hotfix/payment-validation
git tag -a v2.0.1 -m "Hotfix v2.0.1"

git checkout develop
git merge --no-ff hotfix/payment-validation
git branch -d hotfix/payment-validation
```

## Safety Rules for AI Agents

An AI agent should be more conservative than a human operator.

- Always check the current branch before editing.
- Never edit directly on `main`, `master`, or `develop`.
- Do not create commits unless the user explicitly asks.
- Do not push unless the user explicitly asks.
- Do not open pull requests unless the user explicitly asks.
- Do not merge branches unless the user explicitly asks.
- Never force-push unless the user explicitly approves the exact command.
- Never discard user changes to resolve conflicts without explicit approval.

## Decision Guide

```mermaid
flowchart TD
    A["What kind of work is this?"] --> B{"New feature or enhancement?"}
    B -->|"yes"| C["Create feature branch from develop"]
    B -->|"no"| D{"Preparing a planned release?"}
    D -->|"yes"| E["Create release branch from develop"]
    D -->|"no"| F{"Critical production issue?"}
    F -->|"yes"| G["Create hotfix branch from main"]
    F -->|"no"| H["Use feature branch from develop for docs, refactors, tests, or chores"]
```

## Quick Reference

```bash
# Start feature
git checkout develop
git pull origin develop
git checkout -b feature/short-description

# Start release
git checkout develop
git pull origin develop
git checkout -b release/v1.2.0

# Start hotfix
git checkout main
git pull origin main
git checkout -b hotfix/short-description

# Merge with branch history
git merge --no-ff feature/short-description

# Tag release
git tag -a v1.2.0 -m "Release v1.2.0"
```

## Areas to Expand as the Project Grows

The workflow above is intentionally simple. If this becomes a larger project with more contributors, environments, compliance needs, or release pressure, expand the process in these areas.

### Branch Protection

Protect `main`, `master`, and `develop` in the hosting platform.

Good larger-project defaults:

- Require pull requests before merging.
- Require at least one approving review.
- Require CI checks to pass.
- Block force pushes.
- Block branch deletion.
- Require branches to be up to date before merge.

Example policy:

```text
main:
  - pull request required
  - 2 approvals required
  - CI required
  - release manager approval required

develop:
  - pull request required
  - 1 approval required
  - CI required
```

### CI/CD Gates

As the codebase grows, validation should move from "developer remembers to run tests" to automated checks.

Useful CI stages:

- Format and lint checks.
- Unit tests.
- Type checks.
- Integration tests.
- Security and dependency scans.
- Build artifact verification.
- End-to-end smoke tests for release branches.

```mermaid
flowchart TD
    A["Pull request opened"] --> B["Lint and format"]
    B --> C["Unit tests"]
    C --> D["Type or static checks"]
    D --> E["Build"]
    E --> F["Integration or smoke tests"]
    F --> G{"All checks pass?"}
    G -->|"yes"| H["Eligible for review and merge"]
    G -->|"no"| I["Fix branch before merge"]
```

### Release Management

For a larger project, release branches should have a clear checklist and owner.

Consider adding:

- A release manager role.
- A release checklist in `docs/release-checklist.md`.
- Version bump rules.
- Changelog generation.
- Signed or annotated tags.
- Deployment approval gates.
- Rollback instructions.
- Post-release verification steps.

Example release checklist:

```text
- [ ] Release branch created from latest develop
- [ ] Version number updated
- [ ] Changelog updated
- [ ] CI passing
- [ ] Smoke tests passing
- [ ] Release approved
- [ ] main tagged
- [ ] release branch merged back into develop
```

### Hotfix Discipline

Hotfixes become riskier as a project grows because production pressure encourages shortcuts. Keep them small and auditable.

Stronger hotfix rules:

- Require a linked incident, ticket, or issue.
- Limit changes to the production defect only.
- Require a regression test when practical.
- Require explicit approval before merging to `main`.
- Tag the patch release immediately after merge.
- Back-merge into `develop` or the active `release/*` branch before closing the hotfix.

```mermaid
flowchart TD
    A["Production incident"] --> B["Create ticket"]
    B --> C["Create hotfix from main"]
    C --> D["Minimal fix plus test"]
    D --> E["CI and focused validation"]
    E --> F["Approval"]
    F --> G["Merge to main and tag patch"]
    G --> H["Back-merge to develop or active release"]
    H --> I["Close incident"]
```

### Environment Strategy

Gitflow works best when branch purpose maps cleanly to environments.

Common mapping:

```text
feature/*  -> local or preview environments
develop    -> shared development or integration
release/*  -> staging or release candidate
main       -> production
hotfix/*   -> temporary production patch validation
```

For larger teams, document who can deploy to each environment and what checks are required.

### Versioning and Changelog Automation

Conventional Commits can power automated versioning and changelogs.

Consider adding tools or scripts that:

- Infer patch, minor, and major version bumps.
- Generate `CHANGELOG.md`.
- Enforce commit message format.
- Create release notes from merged PRs.
- Fail CI on invalid commit messages.

Example version meaning:

```text
fix(auth): prevent expired session loop      -> patch release
feat(search): add course filtering           -> minor release
feat(api)!: replace token format             -> major release
```

### Code Ownership

As the project grows, add ownership rules so the right people review risky areas.

Possible additions:

- `CODEOWNERS` file.
- Required reviews for security-sensitive files.
- Required reviews for database migrations.
- Required reviews for infrastructure and deployment config.

Example:

```text
/auth/             @security-team
/migrations/       @database-team
/.github/workflows/ @platform-team
```

### Merge Queue

If many contributors merge at the same time, approved PRs can still break each other. A merge queue tests the final combined result before landing.

Use a merge queue when:

- CI is reliable but main still breaks after concurrent merges.
- Multiple teams merge daily.
- Release branches receive many fixes near ship time.
- Re-running checks manually becomes noisy.

### Documentation Set

This tutorial can become the first page in a broader development handbook.

Useful next documents:

- `docs/release-checklist.md`
- `docs/hotfix-playbook.md`
- `docs/branch-protection.md`
- `docs/commit-conventions.md`
- `docs/pull-request-template.md`
- `docs/rollback-plan.md`
- `docs/environment-strategy.md`

### Metrics to Watch

Track whether Gitflow is helping or slowing the team down.

Useful signals:

- Average feature branch age.
- Pull request size.
- Time from PR open to merge.
- Number of merge conflicts.
- Number of failed release candidates.
- Number of hotfixes per release.
- Time to recover from production incidents.

If branches live for weeks, releases are painful, or most work is continuous delivery, simplify the process instead of adding more Gitflow ceremony.

## Keep It Robust but Simple

Use Gitflow only where its extra structure pays for itself: release preparation, production hotfixes, auditability, or versioned release trains. Keep the process simple by making branches short-lived, commits focused, validations automatic, and merges explicit.
