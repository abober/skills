---
name: diagnose-problem
description: Diagnose repeated failures, conflicting evidence, unclear causes, or a claimed blocker. Use when the next action depends on what happened, why it happened, or whether work can proceed. Use a short evidence check for straightforward issues.
---

# Diagnose a problem

## Establish what needs explaining

1. Identify the intended outcome, the observed deviation, and the decision the diagnosis will inform. Use the existing task record when available. Start with primary evidence such as the user instruction, original event, source revision, execution output, or reproducible observation.
2. Separate requirements and decisions from observations and hypotheses. Tie material claims to their source, scope, and time. Code supports claims about implementation. Runtime behavior needs evidence from an actual run. Treat missing measurements as unknown.
3. When order matters, reconstruct the relevant sequence: intended selection, state before the action, intervening changes, actual target, request, and result. Record which events were captured. A later result alone cannot establish what someone intended earlier.

## Run a check that can change the conclusion

4. State the leading explanation and any credible alternative. Identify what observation would weaken each explanation. If new evidence conflicts with your account, revisit your interpretation before changing the system.
5. Choose the smallest reversible check within scope. Before running it, state the question, the input and environment, the action, and how plausible outcomes would affect the conclusion. Confirm that the method can observe the disputed event. Preserve relevant conditions such as concurrency, timing, permissions, or the original input.
6. Label the evidence by what the check actually exercised. A fixture can check a mechanism. Reproducing a reported event requires the relevant conditions and observed behavior. If the issue does not recur, report the tested conditions and what you observed. The original event remains unresolved unless other evidence explains it. If the deciding event was unobservable, identify the gap and use a permitted alternative when available.
7. Retry when another attempt can answer a specific question. Prefer changing a relevant condition, method, or input when that helps distinguish explanations. A bounded retry under the same conditions can test whether a failure persists, provided it stays within scope and cannot duplicate a side effect. If the earlier action might already have taken effect, check its actual outcome before retrying. Honor existing attempt limits. If another run would add no information, revise the explanation or report what remains unresolved.

## Choose tools for the evidence you need

Use the tools available in the task environment. No bundled scripts or specific toolchain are required. Choose a tool that can capture the observation that would change the conclusion.

- **Source and configuration.** Search files with `rg` or an equivalent. Use version history and diffs, such as `git log` and `git diff`, to identify changes and compare revisions.
- **Runtime and event order.** Use logs, traces, or read-only status queries for the relevant run. Correlate timestamps and request or event IDs when available. Record the version and environment.
- **Browser interactions.** Use developer tools or browser automation such as Playwright to observe the target, state before the action, request, and result when they matter.
- **Reproduction and verification.** Use the project's existing test runner or a small reversible check that exercises the relevant conditions and can observe the disputed behavior.

If a capability is missing, use the closest authorized source and state which claim remains unverified.

## Verify whether a blocker is real

8. Name the blocked action and trace the restriction to its source. Distinguish an explicit user limit, an applicable requirement, a missing prerequisite, and an observed technical failure. An earlier agent statement or status label needs corroboration. A failed action does not by itself change authorization.
9. Recover routine, reversible prerequisites within existing authorization. Respect explicit pauses, data boundaries, and technical controls. Verify authority for any consequential expansion, destructive change, or external transfer. Pause the dependent action when a boundary is unresolved and continue useful independent work. Ask a specific question only when the answer is necessary to proceed.

## Close the investigation

10. Bind the conclusion to the actual attempt, revision, and environment. Recheck time-sensitive state before reporting it as current. If the interpretation changes, mark the earlier one superseded and reconcile affected recommendations while preserving the evidence, decisions, and acceptance criteria.
11. Lead with the supported finding and its effect on the user's outcome. Give the decisive evidence and the uncertainty that still matters. When the task includes a fix or another follow-up action, carry it out and verify the result if feasible and authorized. For a diagnosis-only request, report the finding and recommend the next action when useful. If blocked, explain the exact missing condition and who can resolve it. Distinguish successful verification, independent review, user acceptance, and actual execution as separate events.

Use a few sentences for a small discrepancy. For a consequential investigation, keep a compact record of observations, hypotheses, checks, and results. Scale the evidence to the claim and the cost of a wrong conclusion.
