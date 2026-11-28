# Skills

Reusable, portable skills for AI agents.

| Skill | Purpose |
| --- | --- |
| [Diagnose problem](diagnose-problem/SKILL.md) | Investigate failures, conflicting evidence and claimed blockers. |
| [Job opportunity assessment](job-opportunity-assessment/README.md) | Evaluate employers and roles against private candidate criteria; build and maintain candidate context. |
| [Structurizr architecture pack](https://github.com/abober/structurizr-architecture-pack) | Model C4 architecture in Structurizr DSL, then validate, preview and export locally. |

The first two skills are included in this repository. Copy their complete folders into your host's skills directory and use that host's discovery mechanism. Structurizr lives in a separate repository and needs its complete checkout, as described below.

## Install the Structurizr architecture pack

Clone the complete pack and keep its files together:

```sh
git clone https://github.com/abober/structurizr-architecture-pack.git
cd structurizr-architecture-pack
```

For direct use, ask your agent to read `skill/SKILL.md` from that checkout and provide your model sources. The skill links to guides and commands in the pack root, so copying only the `skill` folder breaks those dependencies.

For automatic discovery in a host that follows directory symlinks, run this from the pack root, replacing `/path/to/agent/skills` with the host's existing skills directory:

```sh
ln -s "$(pwd -P)/skill" /path/to/agent/skills/model-architecture-in-structurizr
```

If the host does not follow symlinks, use the direct checkout path instead. See the [pack's installation and quick start](https://github.com/abober/structurizr-architecture-pack#quick-start) for validation, preview and runtime prerequisites.

Candidate profiles, CVs and assessment reports belong outside this public checkout. The job-assessment package includes only a blank template, an entirely fictional example and synthetic evaluation cases. See its README for setup and validation.
