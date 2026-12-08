# Codex Skills

Two reusable [Codex skills](https://developers.openai.com/plugins/concepts/skills) for sustained software work. They contain workflow instructions and supporting references; they do not provide credentials, grant permissions, or install tools.

| Skill | Purpose |
| --- | --- |
| [`goal-progress-guard`](skills/goal-progress-guard/SKILL.md) | Keep a long task tied to an observable outcome, one current ledger, and evidence-backed progress reports. |
| [`multi-agent-orchestrator`](skills/multi-agent-orchestrator/SKILL.md) | Route and verify substantial repository work with bounded context, reusable project intelligence, and risk-aware review. Subagents are optional. |

## Install

Clone this repository, then copy the **whole skill directory**, including its `references/` and `agents/` files, into the Codex skill directory for your project or user account.

```bash
git clone https://github.com/DemaNFox/codex-skills.git
cd codex-skills

# Replace /path/to/project with your repository path.
mkdir -p /path/to/project/.agents/skills
cp -R skills/goal-progress-guard skills/multi-agent-orchestrator /path/to/project/.agents/skills/
```

On Windows PowerShell:

```powershell
git clone https://github.com/DemaNFox/codex-skills.git
Set-Location codex-skills
$target = 'C:\path\to\project\.agents\skills'
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item -Recurse -Force skills\goal-progress-guard,skills\multi-agent-orchestrator -Destination $target
```

For use across all your projects, copy into `~/.agents/skills/` instead. Start a new Codex session in the target project after installation. [OpenAI's installation guidance](https://developers.openai.com/api/reference/cli) describes the project and user skill locations.

The cloned repository is the update source. Pull changes there, review them, and copy the skill directories again. If you modify a project copy, reconcile those changes before replacing it. For an individual project, install only the skill it needs.

## Use

Codex may select a skill when a task matches its description. You can invoke one explicitly with `$goal-progress-guard` or `$multi-agent-orchestrator`. The latter does not require spawning subagents: it also defines a direct path for trivial changes and a single-agent path for substantial work.

These skills organize work; they do not authorize deployments, external writes, model spending, or production access. `goal-progress-guard` does not create a timer or keep running between turns. Use a separate scheduling mechanism when periodic reports are needed.

## Validate and contribute

Run `python scripts/validate.py` to check skill metadata and local references. GitHub Actions runs the same check for every push and pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for change guidelines.

This repository contains reusable skill definitions only. Project ledgers, generated orchestration state, credentials, and task evidence belong in the projects that produce them.

Licensed under [MIT](LICENSE).
