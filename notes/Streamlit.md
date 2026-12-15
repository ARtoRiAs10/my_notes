# Streamlit Practice — essential notes

Repo topic: `Streamlit` · 15 lessons · full lessons live in that repo.

## Topics
- **1. Streamlit execution model** — Apps rerun top-to-bottom on every interaction; caching is explicit.
  - Real-world: Dashboards that feel instant because expensive work is cached.
- **2. Widgets and inputs** — Sliders/selectboxes/text inputs bound to state, and their rerun costs.
  - Real-world: Analytics tools non-programmers can drive safely.
- **3. st.cache_data / st.cache_resource** — Memoising dataframes vs singletons (models, connections).
  - Real-world: A model loaded once per session, not per click.
- **4. Layout: columns, tabs, sidebar, containers** — Composing readable pages without HTML soup.
  - Real-world: Report pages stakeholders actually read.
- **5. Charts: native, Plotly, Altair, PyDeck** — Choosing chart libs and their serialisation costs.
  - Real-world: Map dashboards over delivery data (see practice/plot.py).
- **6. Session state patterns** — Initialising, guarding and namespacing session_state keys.
  - Real-world: Multi-step forms that survive reruns without losing input.
- **7. Forms and batching interactions** — st.form batching so apps do not rerun per keystroke.
  - Real-world: Parameter sweeps evaluated on one explicit Submit.
- **8. File upload/download** — BytesIO handling, size limits and type checks (OWASP).
  - Real-world: Users analysing their own CSVs without server risk.
- **9. Secrets and config** — st.secrets/.env handling — never hard-code keys.
  - Real-world: Apps deployable to Streamlit Cloud with scoped secrets.
- **10. Auth patterns (survey)** — OIDC/query-param approaches and their limits.
  - Real-world: Internal tools gated beyond 'anyone with the link'.
- **11. Multipage apps** — pages/ routing and shared cached loaders.
  - Real-world: Suites of small tools under one navigation.
- **12. Performance profiling** — Callback costs, fragment reruns (@st.fragment) and measured wins.
  - Real-world: A dashboard going from 6s to 400ms per interaction.
- **13. Testing Streamlit apps** — AppTest harness for widget logic without a browser.
  - Real-world: CI catching a broken widget before deploy.
- **14. Deploying: Docker + Streamlit Cloud** — Requirements pinning, headless flags and health checks.
  - Real-world: One Dockerfile moving between local and cloud hosting.
- **15. Capstone: data-explorer app** — Upload→clean→chart→download with caching, tests and a README runbook.
  - Real-world: A complete, shippable Streamlit application.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
