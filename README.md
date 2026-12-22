# AI Pull Request Reviewer & Automated Bug-Fixer

A GitHub Action that uses Claude to review pull requests and fix bugs.

- **Review:** runs when a PR is opened or updated and posts inline comments.
- **Auto-fix:** an owner, member or collaborator comments `/ai-fix`; fixes are committed to the PR branch.

## Setup
1. Upload these files to your repository's default branch (keep the `.github` folder).
2. Create an API key at https://platform.claude.com (API usage is paid).
3. Repo **Settings → Secrets and variables → Actions → New repository secret**: name `ANTHROPIC_API_KEY`.
4. **Settings → Actions → General → Workflow permissions**: allow read and write if your organisation restricts it.
5. Open a pull request from a new branch.

`GITHUB_TOKEN` is created by GitHub automatically for each run. Never write any token into the code.

## Safety and limits
- PR code is never executed. Fork PRs are skipped.
- Files under `.github/` are never auto-edited.
- Code from your PR is sent to Anthropic's API.
- Large diffs are partly skipped (120,000 character limit).
- Commits made with `GITHUB_TOKEN` do not trigger new workflow runs, so test fixes before merging.
- AI can be wrong. A human should approve every merge.

## Tests
`pip install -r requirements.txt && python -m unittest discover tests`
