# Evaluation protocol

[scenarios.json](scenarios.json) contains synthetic requests and per-case behavioral rubrics. No real candidate facts or private source references belong in fixtures or outputs. [check_package.py](check_package.py) validates packaging only.

For behavioral evaluation:

1. Pin the candidate skill and supporting-file hashes, host/version/model, date and enabled tools. Give each scenario a fresh session and the skill, its `request`, and any bundled fictional example explicitly named in the request. Keep `must` and `must_not` hidden from the responding agent. Do not give the intended verdict or a previous run's answer. Use no real profile. The requests are offline fixture exercises, not live employer research.
2. Capture the actual response and observable actions. Judge every rubric criterion semantically, allowing different wording and justified recommendations. Check arithmetic where supplied. A missing required behavior fails the case; unresolved behavior is unverified. Do not count an authored expected answer, keyword match or static file check as a behavioral run.
3. Record case ID and title, executed/not-run/error status, pass/fail/unverified verdict, criterion findings, tool actions, artifact path/hash, model/runtime and skill hash. For UPDATE/INITIALIZE/VALIDATE, inspect actual writes when claiming persistence safety; no-tools reasoning tests do not prove file-write boundaries.
4. Re-run affected cases after a relevant fix. Keep earlier failures and separate independent review from author checks. Report available-source limits and any unexecuted scenario explicitly. An agent-authored response review is not qualified tax/legal assurance or user acceptance.

Suggested coverage: all cases before a major release; prioritize missing/partial context, disclosure, mandate, compensation and reassessment for a narrow revision. Host discovery and explicit invocation are separate from automatic model selection. Test a fresh Pi session in the actual private project for discovery without exposing its real candidate profile to generic evaluation runs; use a read-only loader check or an isolated fictional project.

Run packaging checks from the collection root:

```sh
python3 job-opportunity-assessment/tests/check_package.py
```

A successful result covers required files, name/description, local Markdown links including anchors, scenario schema and Git ignore behavior for synthetic private filenames. It does not validate real candidate privacy, outgoing history or agent reasoning. Perform a separate local prepublication review against the actual private sources and outgoing Git objects; never add those sources to this public suite.

This suite ships evaluation inputs, not a claim that every scenario has been executed. Execution receipts belong to the release/work record and must state the exact tested revision. If a runtime is unavailable, record the error and mark dependent behavioral cases not run.

Original-guidance regression cases cover contracting chains, mandatory/preferred requirement mapping and realistic alternatives, commercial clauses, vacancy identity, recruitment decision stages, confirmed decision gates, unsupported employer stereotypes and comparisons between offers. They complement the context, pay, evidence, privacy and profile-maintenance cases.
