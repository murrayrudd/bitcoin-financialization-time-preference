# Bitcoin financialization and effective time preference

**Murray A. Rudd** · December 2026 working paper · Replication package **1.0.0**

**[Download the full working paper (PDF, 39 pages)](https://github.com/murrayrudd/bitcoin-financialization-time-preference/raw/main/paper/Rudd-2026-Bitcoin-financialization-and-effective-time-preference.pdf)** · [View on GitHub](paper/Rudd-2026-Bitcoin-financialization-and-effective-time-preference.pdf)

December 13, 2026 · [SSRN abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7823578) · [10.2139/ssrn.7823578](https://doi.org/10.2139/ssrn.7823578)

Who can transfer the Bitcoin, and who can decide to leave an investment alone? A holder can keep the keys and still have to justify the position at regular intervals. An investor who delegates custody may have more time to consider what the savings will pay for in retirement. The model compares these arrangements for the same holder, with the same Bitcoin exposure and underlying psychological patience.

## Research history and model development

| Working paper | Replication materials |
| --- | --- |
| **December 2026** · [*Bitcoin financialization and effective time preference*](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7823578) · [DOI](https://doi.org/10.2139/ssrn.7823578) | [Separate activities and review requirements](expanded/) · [Table and figure guide](expanded/README.md) · [Results](expanded/results/) |
| **November 2026** · [*Financialization and the Erosion of Patience*](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7682178) · [DOI: 10.2139/ssrn.7682178](https://doi.org/10.2139/ssrn.7682178) | [Original package 0.5.1](https://github.com/murrayrudd/bitcoin-financialization-time-preference/tree/90dccd9a8251f52e186b5b79fe8cd47f1746a2da) · [Pooled model 0.5](model/) · [Original figures](publication/) |

The November paper treated engagement as one activity. In its reference comparison, the normalized effective discount rate was **0.397** for independent holding and **0.767** for a financial service involving consequential review. Both were below the common baseline of 1. That baseline is a modeling convention, not an observed rate before Bitcoin adoption.

The December paper separates technical practice from consideration of future needs. Delegating wallet management can free attention for planning. A requirement to review performance can absorb some of that attention and increase the pressure to reconsider the investment, even when no sale is required. The original result remains reproducible under the earlier assumptions. The broader analysis identifies when the ranking can reverse.

**Download a specific package:** [December 1.0.0 ZIP](https://github.com/murrayrudd/bitcoin-financialization-time-preference/archive/refs/heads/archive/december-2026-v1.0.0.zip) · [November 0.5.1 ZIP](https://github.com/murrayrudd/bitcoin-financialization-time-preference/archive/90dccd9a8251f52e186b5b79fe8cd47f1746a2da.zip)

## What changes when review becomes mandatory?

In the [Table 3 comparison](expanded/results/table3.csv), the delegated service is the same in both cases. Only the minimum monitoring requirement changes.

| Arrangement | Normalized effective discount rate |
| --- | ---: |
| Delegated custody, voluntary review | 0.376 |
| Independent holding | 0.397 |
| Delegated custody, required review | 0.417 |

Here, both the holder’s understanding of future needs and the pressure to respond favor delegation when review is voluntary. Both favor independent holding when the minimum binds. A minimum below the amount the holder would choose has no effect.

Across [972 paired configurations](expanded/results/minimum_effect.csv), the requirement raised the rate relative to voluntary review in 953 and lowered it in 19. Of the 155 configurations in which voluntary review gave a lower rate than independent holding, [57 crossed above it](expanded/results/crossings.csv). In five of those cases both underlying influences reversed together, as in Table 3. These counts describe the experimental design. They do not estimate the prevalence of any outcome among Bitcoin holders.

## Reproduce both papers

[Download the repository](https://github.com/murrayrudd/bitcoin-financialization-time-preference/archive/refs/heads/main.zip) or clone it. From the repository root, use Python 3.12 in a fresh environment:

~~~bash
python -m pip install -r requirements.txt
python scripts/verify_package.py
python scripts/reproduce.py --full --figures
~~~

The calculations use no investor data or external services. The full run works in a temporary directory and compares all 42 regenerated CSV tables with the saved results. See [reproduction instructions](docs/REPRODUCING.md) and the [verification record](docs/VERIFICATION.json).

## Find the evidence

| Material | December analysis | November analysis |
| --- | --- | --- |
| Model and experiments | [Allocation, timing and tests](expanded/model.py) · [Manuscript calculations](expanded/manuscript.py) | [Pooled solver](model/src/model.py) · [Experiments](model/run_experiments.py) |
| Tables and figures | [Current manuscript map](expanded/README.md) | [Earlier manuscript map](docs/MANUSCRIPT_MAP.md) |
| Numerical checks | [Comparison with original code](expanded/results/original_check.json) · [Numerical checks](expanded/results/verification.json) | [Regression tests](model/tests/verify.py) · [Check results](model/results/verification.json) |
| Interpretation | [Review thresholds](expanded/results/review_boundaries.csv) · [Paired comparisons](expanded/results/table7.csv) | [Assumptions](model/docs/assumptions.json) · [Evidence ledger](model/docs/evidence_ledger.csv) |

## Citation

Cite the paper corresponding to the analysis and report the package version and commit used. [CITATION.cff](CITATION.cff) identifies the current paper and lists the earlier paper separately.

- Rudd, M. A. (2026). *Bitcoin financialization and effective time preference*. SSRN working paper, December 13. [10.2139/ssrn.7823578](https://doi.org/10.2139/ssrn.7823578). Replication package 1.0.0.
- Rudd, M. A. (2026). *Same Bitcoin, Different Time Horizons: Financialization and the Erosion of Patience*. SSRN working paper. [10.2139/ssrn.7682178](https://doi.org/10.2139/ssrn.7682178). Replication package 0.5.1.

[Version history](CHANGELOG.md) · [Source and preservation details](docs/PROVENANCE.md)


## License

Original project code and associated software documentation are available under the [MIT License](LICENSE.md). The working paper is © 2026 Murray A. Rudd and is excluded from the software license. See [license scope](LICENSE_SCOPE.md) for the distinction between software and scholarly material. Third-party works retain their source terms.

## Author

**Murray A. Rudd, Ph.D.**  
Futures Insight Research

- ORCID: [0000-0001-9533-5070](https://orcid.org/0000-0001-9533-5070)
- SSRN: [Author profile](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=5958022)
- Google Scholar: [Profile](https://scholar.google.co.uk/citations?hl=en&user=84qbofEAAAAJ)
