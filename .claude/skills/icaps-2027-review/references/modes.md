# Alternatives to one full review

Use the requested mode, not every available output. For any full report or panel judgment use `report.md` in this directory. If both independent simulation and synthesis are requested, complete the simulation before opening the supplied reviews.

## Partial inputs

- **Title or abstract only.** State what a bidder would infer about the problem, advance, evidence and audience. Identify a credible misreading, cite the phrase that causes it, and suggest a minimal clarification consistent with the timing rules in `venue.md`. Preserve the evidence level: e.g., “fewer expansions in five domains” does not establish heuristic dominance or faster runtime. Ask which interpretation is meant rather than writing in a stronger result. Give an abstract-readiness judgment, not a paper score or a prediction about reviewer hostility.
- **Partial paper.** Assess only the available claims, state the missing evidence that prevents a global judgment, and avoid a full-paper score. Do not mark material omitted from the excerpt as missing from the submission.
- **Artifacts only.** Use the artifact checks in `technical.md`. Give the tested scope, a concrete discrepancy or verified result, and limits. No manuscript verdict.
- **Reviews without a manuscript.** Attribute themes, contradictions, duplicate sources and questions to reviewer IDs. Label claims unverified against the paper. Report supplied recommendations as given, not your own verdict. A supplied response can still be checked for responsiveness using the rebuttal instructions. Ask for the exact paper version if factual adjudication is wanted.

## Synthesize supplied reviews against the paper

Trigger when asked to merge, check or adjudicate reviews, or when both the paper and reviews are provided for an overall assessment. Honor an explicit blind-only request by leaving reviews aside. Distinguish feedback on this paper from unrelated style exemplars.

1. Keep the paper-only assessment. Identify the version each review discusses. Assign stable IDs such as R1 and R2; distinguish supplied, simulated and author statements. If earlier opinions were already visible, do not claim a blind read.
2. Split each review into individual substantive claims for and against acceptance. Group by underlying issue, retaining IDs. Tag copied or near-identical reviews as possible duplicates, not independent corroboration. Preserve a lone technically decisive objection.
3. Check each factual premise against the exact paper location, relevant supplement or verified literature. Record supported, partly supported, contradicted, version-dependent or unresolved. Separate subjective importance from checkable correctness. Check whether a repeated misunderstanding reveals a real exposition problem.
4. Adjudicate by evidence. Explain the strongest conflicting interpretations, which the text supports, and any residual uncertainty. A real flaw can be outweighed by a surviving contribution; a majority can share one factual mistake. Reconsider the provisional verdict only for a stated substantive reason. Do not convert review counts into probabilities.
5. Return one coherent simulated review in a single voice. Unless the user asks for just that review, append a compact **Review reconciliation** for contested or decisive issues: reviewer IDs, finding, paper locator, disposition and effect on judgment. Include important discarded claims here rather than repeating them as weaknesses. If requested, show input scores on their original scales.

Example: R1 and R3 say “one seed”; R2 cites §4. If §4 gives five training seeds but one evaluation rollout per seed, distinguish those sources of variation. Credit the repetitions and assess what the reported spread measures. Neither the majority nor the existence of five seeds resolves that question by itself.

## Simulated panel

Only on request. Default to three readers: a specialist on the core technical claim, a reader skilled in the paper's evidence type, and a broader planning researcher assessing significance and accessibility. Adjust to the actual contribution. Use a neighboring-field expert for the special track. Each evaluates the entire paper, not just one checklist.

When separate readers are available, give each only the same manuscript, permitted supporting material, review guidance and their expertise lens. Withhold other reports and your verdict until all assessments are in. Otherwise label the result as perspective passes by one model. Never claim statistical independence. Allow overlap, agreement or genuine disagreement; prescribe no score distribution or personalities.

Give compact individual reports with the main reason for and against, a specific anchor, a consequential question if any, recommendation and confidence. Then write a simulated senior-PC synthesis: point of agreement, most important dispute, evidence resolving it or keeping it open, and a reasoned recommendation. Distinguish pre-response judgment from any actual response supplied.

## Rebuttal rehearsal

Use the user's actual reviews if supplied; otherwise label questions as simulated. Rank issues by their ability to change the recommendation. For each, identify what can be answered from the submitted work and what remains unsupported. For a supplied reply, state what it resolves, what it concedes and why the recommendation changes or stands. Apply the response rules in `venue.md`. Never make up experiments, page references, reviewer reactions or promised revisions. Draft a reply only if asked.

## Private author triage or focused audit

For readiness, rejection risks, or requested fixes, separate author advice from the review. Prioritize concrete changes by impact: submission blockers, changes affecting the scientific verdict, then low-cost polish. Tell the author where to edit, what to replace or cut, and whether narrowing the claim suffices or new evidence is essential. A genuinely useful follow-up is not automatically a blocker. For a narrow request (e.g., proof, PDDL, statistics, anonymity), return that audit with evidence and limits, not the whole report.
