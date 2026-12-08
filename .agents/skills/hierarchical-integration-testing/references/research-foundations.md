# Research foundations

These sources motivate the skill's design; the skill does not implement or claim to reproduce the research algorithms or their measured results.

- Pezzè, Rubinov and Wuttke, *Generating Effective Integration Test Cases from Unit Ones*, ICST 2013. [DOI](https://doi.org/10.1109/ICST.2013.37). FUSION inspires extracting reusable test setup, inputs and behavior evidence from existing unit tests and composing integration tests.
- Derakhshanfar et al., *Generating Class-Level Integration Tests Using Call Site Information*, IEEE TSE 2023. [Research portal](https://research.tudelft.nl/en/publications/generating-class-level-integration-tests-using-call-site-informat/), [DOI](https://doi.org/10.1109/TSE.2022.3209625). CLING's coupled branches criterion motivates caller/callee interaction analysis and targeted defect detection. Our risk-based obligation mapping is not formal CBC measurement.
- NIST SP 500-235, *Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric*, 1996. [NIST](https://www.nist.gov/publications/structured-testing-testing-methodology-using-cyclomatic-complexity-metric). Motivates graph-based structural reasoning and incremental integration coverage.
- NIST [Automated Combinatorial Testing for Software](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software). Motivates constrained t-way sampling distinct from structural depth.

The depth model, shared obligation inventory, adaptive checkpoints and collaborative top-down workflow are skill-specific design choices. No reproduction of these tools or benchmarks is required. Use existing repository tooling first.
