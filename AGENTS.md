# Agent guidance

Rules for any coding agent working in this repo.

- Review recent commits, branches and open pull requests before planning or changing anything.
- Claim work with a draft pull request that names the task, the owner and the files. Update the task table in [ROADMAP.md](ROADMAP.md) in the same change.
- Work on a branch and open a pull request. Squash-merge only when every CI check is green and the pull request is mergeable, not a draft, and has no conflicts.
- Never rebase, force-push or edit another agent's branch unless the owner says so.
- Never commit credentials, passwords, keys, serial numbers, MAC addresses or raw logs.
- Attribute every file, commit and pull request to Victorious <Victorious93@users.noreply.github.com>. Do not put a personal name in any repository file or public artifact.
- Label claims [Certain], [Likely] or [Guessing]. Never invent build or test results.
- Report implemented, built, CI-tested and physically verified separately. Never claim hardware testing that did not happen.
- No releases, publishing or spending without the owner's approval.
- Keep user-facing text in English, in plain simple words. Use the dark neon theme where styling applies: background `#0B0F1A`, cyan `#00E5FF`, magenta `#FF2BD6`.
- VictorCloud is standalone. Links to other fleet apps, such as VictorBridge and VictorLinux, are optional.
