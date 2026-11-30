# HEO — current PI-review manuscript state, 2026-11-30

**Current state: language review applied, independent caption audit produced, awaiting PI caption approval and existing-source checks. Not submission-ready.** This supersedes the November 27 integrated working draft. The PI asked to apply the accepted edits, review all captions independently, and update GitHub. No new experiments, FEM, or additional fixed-potential/model analysis were requested.

## Read first

1. [Current revised Results/Discussion §§2.3–2.6, Conclusion, GITT methods, main captions and 26 ordered references](manuscript/HEO_2026-11-30_REVISED_RESULTS_DISCUSSION_AND_REFERENCES.md).
2. [Current focused SI text and all tables](manuscript/HEO_2026-11-30_FOCUSED_SI_TEXT_AND_TABLES.md).
3. [Independent caption audit and exact public caption transcript](manuscript/HEO_2026-11-30_INDEPENDENT_CAPTION_AUDIT.md): per-item PASS/MUST FIX/NOT VERIFIED, actual Word hashes and scope of change. Caption approval is **pending**, not a release clearance.
4. [PI-locked Abstract/Introduction](manuscript/HEO_2026-11-11_PI_LOCKED_ABSTRACT_INTRODUCTION_AND_DECISION_LOG.md); wording locked. November 30 reference-finalization added only citations to Introduction and ordered the 26-entry bibliography. The latest language pass leaves the entire front matter and Conclusion XML-identical to that source.
5. [November 27 source/evidence record (historical)](START_HERE_CURRENT_STATE_2026-11-27.md); [Nov 23 claim/source audit](manuscript/HEO_2026-11-23_REFERENCE_CLAIM_AND_SUBMISSION_GATE_AUDIT.md); [Fig3 source request](manuscript/HEO_2026-11-11_FIGURE3_SOURCE_CHECK_AND_STUDENT_DATA_REQUESTS.md).
6. [November 30 Figure 6 reproducibility guide](modeling/2026-11-30/README.md). Older voltage-window/prediction experiments remain archived internal findings, not current manuscript results.

## Retrieve these exact working Word files from PI-accessible files

- HEO_Manuscript_Language_Reviewed_2026-11-30.docx
- HEO_SI_Language_Reviewed_2026-11-30.docx
- HEO_Figure_Table_Captions_for_PI_Review_2026-11-30.docx (25 complete captions)
- Historical baselines preserved: HEO_Manuscript_References_Finalized_2026-11-30.docx, HEO_SI_Focused_2026-11-30.docx and November 27 integrated files. Private Word binary files, comments, raw workbooks and pulse-level measurement data are excluded from public GitHub.

## Scientific message and scope

- First lithiation: t63 landmarks L1/L3/L4 after-pulse indices HEO 6/25/55, BM-HEO 9/38/60, Mg-HEO 7/24/42, BM-Mg-HEO 9/35/46. BM raises R2 charge (+166.7/+150.0) while lowering R3 (−133.3/−116.7); Mg lowers R3 most (−200.0/−183.3 mAh/g). Both reduce R3 through different operational boundary movements. No one-to-one redox-reaction or phase-specific charge assignment.
- The important link to subsequent behavior is **opposite delithiation charge effects despite the shared first-lithiation R3 decrease**. BM increases C1 delithiation charge by +96.3/+67.5 mAh/g (Mg-free/Mg-containing); Mg decreases it by −246.6/−275.4 (unmilled/milled). Both directions persist through C3. The data do not identify which portion of individual R2/R3 charge is recovered in a later half-cycle.
- Figure 6a,b whole-half-cycle nominal charge includes terminal partial pulses. Figure 6c,d shows BM-minus-unmilled Δt63 at identical cumulative nominal delithiation charge across C1–C3 for the Mg-free and Mg-containing pair. First pulse after reversal shown separately. Of 214 matched complete-pulse pairs from second onward, 214 have positive Δt63 and negative ΔF300. With first pulse, 216/220 positive Δt63. Means C1–C3 +130.0,+99.2,+94.0 s and +54.4,+58.3,+55.3 s; compare at identical charge coordinates, not identical microscopic states. Higher recoverable charge coexists with slower normalized finite-window voltage recovery.
- SI Figure S9 absolute t63 trajectories vs charge; Figure S10 literature-guided first-lithiation region sketch. Former November 27 S9–S11 voltage-matched/conditional-prediction figures removed from current SI per PI preference. No fixed-voltage novelty claim or additional model performance claim in paper. S5 redundant section consolidated into S2; current SI headings S1–S9, Fig S1–S10 and Table S1–S9.
- GITT nominal 100 mA/g, 600 s on/3600 s rest, 16.6667 mAh/g per complete pulse. Main t63 time elapsed from E(3 s) to 63.212% signed recovery to E(3600 s); F300 separate E(10 s)–E(3500 s) normalized recovery fraction. One cell per material; successive pulses/cycles not independent cells. No verified equilibrium OCV, diffusion coefficient or microscopic reaction rate inferred.
- §2.6 revised to distinguish measured region localization and evidence-based physical hypotheses: accessibility of oxide domains with milling; competing reduced redox inventory (if Mg substitutes reducible transition metals) and residual-oxide stabilization for Mg; delayed re-equilibration as plausible R3 late-time recovery origin; no claim that R3 charge transfers to R2 or that milling accelerates all kinetics.

## Next actions — prioritize closure, not further exploratory analysis

1. PI independently read the caption-only Word review. Audit identified Figure 5(b,c) missing light-color legend entries (Mg-containing/ball-milled). Proposed add legend entries without changing data. Figure 2 artwork has clipped XPS axis tick endpoints; SI S1/S2 legacy rasters have clipped axis labels/stray marks. Decide whether to redraw or remove redundant SI S1, ensure Figure 3 source and protocol first. S3 time-ratio y-axis label fixed and original curve pixels retained; exact legacy t50/t90 and endpoint provenance still require original source or redraw.
2. Resolve original HRTEM CoGa₂O₄ indexing for Ga-free HEO; raw FFT/d-spacings/PDF card. Mg precursor, stoichiometry/substitution, actual phase/bulk XRD/ICP, XPS calibration/Cr and O assignments, BET degas; cell/active loading/actual current, C-rate basis, electrolyte/FEC, cutoff and GCD original numerical source. Word highlighted holds and comments preserved.
3. Address any PI caption decisions locally, re-extract/rerender exact final Word files, and verify cross-references and figure/table labels before submission. Independent cell-repeat limitation remains; no new experiments planned. No journal selected or paper submitted. Only after PI acceptance and source fixes mark the toolkit caption gate cleared.

Future repository changes only on explicit PI request. Follow [Yoon Lab Publication Toolkit](https://github.com/tyoon-lab/Yoon-Lab-Publication-Toolkit/blob/main/MANUSCRIPT_VOICE_CONSTITUTION.md).
