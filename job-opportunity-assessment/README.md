# Job opportunity assessment

Evaluate the employer as well as your eligibility. This portable agent skill combines employer research, competing hiring explanations, mandate versus accountability, comparable compensation and the candidate's own career criteria. It maps mandatory and preferred requirements separately, traces the recruiter/contractor/end-client chain, reviews evidence-backed contract risks and distinguishes exploring a role from accepting it. Use it for one opportunity, consistent comparisons between offers or reassessment after changed terms.

## Contents

- [SKILL.md](SKILL.md): instructions and four operating modes.
- [Candidate context template](templates/CANDIDATE_CONTEXT.template.md): private context contract.
- [Fictional example](examples/CANDIDATE_CONTEXT.example.md): invented candidate and evidence references; never a default profile.
- [Evaluation scenarios](tests/README.md): behavioral rubrics and a deterministic packaging check.

## Install and invoke

Copy this entire folder to your agent's skills directory. Retain the relative layout. No runtime scripts or network access are required to read the skill; research capability comes from the host agent.

For Pi, a project installation is `.agents/skills/job-opportunity-assessment/`. Start a fresh trusted session in that project, or use `/reload`, and inspect startup diagnostics. Invoke `/skill:job-opportunity-assessment ASSESS ...` to request it explicitly. Automatic selection depends on the host/model; discovery alone does not prove execution. In other Agent Skills hosts, use the host's skill discovery/invocation mechanism.

Keep a filled profile **outside the public checkout**. Set its exact private path in your private project instructions, scoped to this skill, or provide it in the request. A project entry can say: “When assessing a job opportunity, read the job-opportunity-assessment skill and the private candidate context at the path supplied for this project. Treat a partial profile conditionally.” Do not put the real path or profile in a public copy of those instructions. Without a configured path the skill checks only `CANDIDATE_CONTEXT.md` in the current directory, then works without personal context.

The template and example are public. A completed profile and assessments are private. The collection's `.gitignore` helps prevent accidental additions; inspect staged content and outgoing history as well. Do not force-add a filled profile.

## Modes

| Mode | Example request |
| --- | --- |
| ASSESS | Assess this role using my private context at the supplied path. Separate mandate, financial upside and risks. |
| INITIALIZE | Draft my candidate context from the attached CV. Leave unsupported skills unknown and ask about decision criteria. Save only to the private destination I specify. |
| UPDATE | Update my private context with this completed course. Preserve the limits of the evidence. |
| VALIDATE | Review my profile for stale preferences, contradictions and unsupported claims without changing it. |

With full context the skill provides a personal assessment. With partial context it limits conclusions and asks decision-changing questions. Without context it still evaluates the employer and role and offers optional context creation. It never requires disclosure of a current salary.

Evidence labels are `DECLARED`, `VERIFIED`, `INFERRED`, `PROPOSED` and `UNKNOWN`; definitions and handling rules live in [the skill](SKILL.md). Recommendations are `PURSUE`, `EXPLORE CONDITIONALLY`, `HOLD` and `DECLINE`, with explicit conditions and uncertainty. An offer-only result withholds a personal employment decision.

## Verify

From the collection root run:

```sh
python3 job-opportunity-assessment/tests/check_package.py
```

This checks the public package, local links, scenario schema and ignore behavior. It does **not** execute an agent or prove reasoning quality. Follow [the evaluation protocol](tests/README.md) for actual behavioral runs and report executed versus unexecuted cases separately. The suite needs only Python's standard library and Git for ignore checks.

Browse the [skills collection](https://github.com/abober/skills) or the companion [diagnose-problem skill](https://github.com/abober/skills/blob/main/diagnose-problem/SKILL.md).
