# December manuscript: table and figure guide

[Replication instructions](../docs/REPRODUCING.md) · [Research history](../README.md) · [December paper](https://doi.org/10.2139/ssrn.7823578) · [November paper](https://doi.org/10.2139/ssrn.7682178)

The programs in this directory implement the expanded model. The full run also regenerates the pooled results used in Tables 4 and B2–B3 and Figure B1. Paths below are relative to the repository root; unqualified program and image names are in `expanded/`.

## Table and figure index

Below, R/ means [expanded/results/](results/) and P/ means [model/results/](../model/results/).

| Manuscript | Source or output | Selection |
|---|---|---|
| Table 1 | Concept definitions; model.py | Institutional inputs, chosen activities and derived states. |
| Table 2 | model.py; R/cases.csv | Regimes H, F, D, I, S and M; use x, p, gamma and lam. |
| Table 3 | R/table3.csv; manuscript.py | Technical readiness. Compare optional and required against independent. Unused attention = 1 − h − n. |
| Table 4 | P/named_endpoints.csv; R/cases.csv | At complementarity 0, commitment_strength 0.75 and support_capacity_productivity 2.5; cross-check case pooled, H/F/D/I/S/M. |
| Table 5 | R/cases.csv | R for H, D, M, F, avoid and minimum; cases pooled, shared readiness and technical readiness. |
| Table 6 | R/isolated_features.csv; R/grid_summary.csv | Count D, M, F, optional and minimum above H and D in the same rows. For the last three use domain full, regimes high/optional/required and column positive in grid_summary. |
| Table 7 | R/minimum_effect.csv → R/table7.csv | Signs of vs_H_optional and vs_H_required in the same configuration. R/crossings.csv identifies the 57 crossings. R/counts.json records the subsets. |
| Table B1 | P/configuration.json; model.py | Common parameters and reference inputs. |
| Table B2 | model/run_experiments.py; P/summary.json | P/institutional_factorial.csv, paired_factor_effects.csv, four_factor_shapley.csv, support_capacity_sweep.csv, pressure_loading_sweep.csv, complementarity_paths.csv, joint_stress_grid.csv, structural_variants.csv and stake_scaling_paths.csv. |
| Table B3 | P/temporal_link_removals.csv | Temporal interventions, original reference allocation. |
| Figure 1 | Figure-1.emf | Author’s diagram, embedded in the manuscript. The earlier diagram (art.py → flow.png) is retained for comparison. |
| Figure 2 | manuscript.py → R/floor.png and .pdf | R/floor_path.csv and R/review_boundaries.csv. |
| Figure 3 | figures.py → R/review.png and .pdf | R/curves.csv for shared readiness; solve at varying r for technical readiness. |
| Figure 4 | figures.py → R/timing.png and .pdf | Time since the switch on both axes. Panel A gives the rate at that date and B its average since the switch. Circles and squares show equality for pooled and shared readiness, respectively. For the crossing checks see R/switches.csv and R/matched_delays.csv. Gradual paths are in R/gradual.csv. |
| Figure B1 | manuscript.py → R/B1.png and .pdf | P/four_factor_shapley.csv at the Table 4 settings. |
| Figure B2 | mono.py → relief.png | Pooled service comparisons by provider productivity, k = 0 and 0.75. |
| Figure B3 | art.py → comp.png | Routine delegation, changing reward, two attention budgets. |

## Reading the output

H = independent holding; D = routine delegation; M = rewarded monitoring without added pressure; F = consequential service without anticipated response cost; I = independent control with consequential review; S = supported independent holding; SF = supported independent control with consequential review. The optional costly service is labeled avoid in cases.csv, and the required service is minimum. In state records D denotes capacity; in comparisons with named regimes D denotes the routine rate.

m = practice, u = interpretation, h = m + u, n = monitoring. A is maintained understanding, v is raw pressure, y is pressure relative to capacity, and R is the normalized rate. In the pooled case only h is chosen for engagement; m and u there are bookkeeping allocations. The older variable commitment_strength corresponds to the weight on understanding, κ. In grid files w_input = 0 denotes matching the scale to the independent allocation, not a literal zero task scale.

- Sections 4.1–4.2: with a unit budget, technical readiness, r = 0 and a linear response cost coefficient of 1.5, voluntary n is 0.132428. Equality with independent holding occurs at 0.173842 for y, 0.279418 for R under Equation 5 and 0.379060 for A. Select psi = 1, r = 0, dp = 2.5, xi = 0.1 in R/review_boundaries.csv. The minimum of 0.4 is illustrative. R/sensitivity.csv removes pressure erosion or changes the learning contribution of practice. R/costs.csv records the quadratic comparison.
- Sections 4.3–4.5: manuscript.py prints the two pooled ratios. R/fixed_scale.csv holds the task scale at 0.5. R/task_boundaries.csv and R/cost_boundaries.csv locate learning and cost thresholds.
- Section 4.7: R/counts.json distinguishes increases (953) from changes of rank (57) and changes with both states aligned on both sides (5). The latter require order_H_optional = down and order_H_required = up in the same row. R/isolated_features.csv also supplies the test `D < optional < M` (643). The 972 paired rows are design points, not samples of investors.
- Appendix B6: see P/verification.json, R/verification.json and R/original_check.json. The field table3_cells in R/verification.json refers to the historical pooled check, now Table 4. The checks for Tables 3 and 7 are in manuscript.py.
