# R Practice — essential notes

Repo topic: `R-` · 20 lessons · full lessons live in that repo.

## Topics
- **1. R setup: RStudio, renv and CRAN** — Reproducible environments with renv lockfiles and project layout.
  - Real-world: Analyses a reviewer can re-run a year later byte-identically.
- **2. Vectors, types and recycling rules** — Atomic vectors, NA semantics and recycling surprises.
  - Real-world: Data cleaning where recycling bugs silently duplicate rows.
- **3. Data frames and tibbles** — tibble printing, tribbles for tests and column typing.
  - Real-world: Publication tables generated from analysis frames directly.
- **4. dplyr verbs** — filter/mutate/arrange/summarise and pipe semantics.
  - Real-world: Monthly KPI reports audited by non-programmers reading code.
- **5. tidyr reshaping** — pivot_longer/wider and making tidy data boundaries explicit.
  - Real-world: Chart-ready data from messy wide hospital exports.
- **6. ggplot2 grammar of graphics** — Layers, scales, facets and publication themes.
  - Real-world: Journal-ready figures reproducible from script in one command.
- **7. Strings and regex (stringr)** — Safe captures, factor levels and locale-aware sorting.
  - Real-world: Parsing free-text clinical notes into coded categories.
- **8. Dates: lubridate/time handling** — Time zones, intervals and DST traps.
  - Real-world: Epidemiology curves aligned to specimen dates, not report dates.
- **9. Factors and ordered categories** — Level ordering, relevel and contrast traps.
  - Real-world: Survey results charted in questionnaire order.
- **10. Programming with purrr** — map/imap/safely patterns replacing loops over files.
  - Real-world: Batch-processing 500 clinic files with per-file error capture.
- **11. Functions, scoping and debugging** — traceback reading, browser() and defensive checks.
  - Real-world: Production reports that fail loudly instead of publishing wrong numbers.
- **12. Joining and keys (relational thinking)** — join contracts, many-to-many warnings and key validation.
  - Real-world: Merging finance and activity data without silent row explosion.
- **13. Modelling: lm/glm basics** — Formula interfaces, diagnostics and tidy model outputs (broom).
  - Real-world: Regression appendices generated alongside the paper.
- **14. Simulation and inference** — Permutation/bootstrap thinking and seeded RNG discipline.
  - Real-world: Confidence intervals reviewers can reproduce exactly.
- **15. Testing R code (testthat, TDD)** — testthat expectations and Given/When/Then validation.
  - Real-world: Data pipelines whose logic changes are regression-tested.
- **16. Shiny basics** — Reactive inputs/outputs and app deployment survey.
  - Real-world: Internal dashboards for operations teams (see also Streamlit repo).
- **17. Performance: vectorisation and data.table** — Avoiding loops, data.table keys and profiling with profvis.
  - Real-world: 10M-row claims data summarised in seconds.
- **18. Reporting: Quarto/R Markdown** — Literate reports mixing code, tables and narrative.
  - Real-world: Regulatory submissions reproducible end to end.
- **19. Security and data hygiene (OWASP-adjacent)** — Never commit real data, de-identify early, secret-free scripts.
  - Real-world: Health-data analyses safe to share and audit.
- **20. Packaging functions into an R package** — usethis/pak basics and roxygen documentation.
  - Real-world: A lab's cleaning rules shared across studies.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
