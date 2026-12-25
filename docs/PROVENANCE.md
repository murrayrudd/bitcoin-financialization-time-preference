# Source and preservation

The [November source commit](https://github.com/murrayrudd/bitcoin-financialization-time-preference/tree/90dccd9a8251f52e186b5b79fe8cd47f1746a2da) preserves the complete 0.5.1 distribution for [SSRN 7682178](https://doi.org/10.2139/ssrn.7682178), including its original README, citation, scripts, verification report and checksums. The files in `model/` and `publication/` retain their original contents and paths here. The version 0.4 files in `model/previous/` are regression fixtures.

The [December paper](https://doi.org/10.2139/ssrn.7823578) adds [separate activities](../expanded/model.py), [experimental results](../expanded/results/), [manuscript calculations](../expanded/manuscript.py) and plot sources. The December driver uses the original model directly. The [comparison script](../expanded/compare_original.py) authenticates the original solver by its Git blob ID and checks engagement, monitoring, understanding, capacity, pressure and the normalized rate in 972 cases. See the [comparison results](../expanded/results/original_check.json).

The [November archive branch](https://github.com/murrayrudd/bitcoin-financialization-time-preference/tree/archive/november-2026-v0.5.1) and [December archive branch](https://github.com/murrayrudd/bitcoin-financialization-time-preference/tree/archive/december-2026-v1.0.0) identify the packages for each paper. The main branch carries subsequent bibliographic updates.

The [full verification record](VERIFICATION.json) covers both models. [MATERIALS_MANIFEST.json](../MATERIALS_MANIFEST.json) covers the files in this package except itself. The manuscript number, software package version and original model number serve different purposes; see the [version history](../CHANGELOG.md).

The repository includes the [December working paper](../paper/Rudd-2026-Bitcoin-financialization-and-effective-time-preference.pdf) and replication materials for both studies. The original evidence ledger describes the research used in the November study. Neither analysis uses investor records.
