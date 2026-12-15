# JavaScript Practice — essential notes

Repo topic: `javaScript_Practice` · 20 lessons · full lessons live in that repo.

## Topics
- **1. JavaScript values, types and coercion** — Dynamic typing, == vs ===, NaN, and choosing explicit conversions.
  - Real-world: Form handling where '0' == false bugs corrupt checkout totals.
- **2. Variables: var/let/const and scoping** — Block scope, TDZ and preferring const for bindings.
  - Real-world: Preventing accidental reassignment bugs in shared frontend state.
- **3. Functions, arrow functions and this** — Lexical this, callbacks, and pure-function style for testability.
  - Real-world: Event handlers and React props without binding bugs.
- **4. Arrays and objects mastery** — map/filter/reduce, spread, destructuring and immutable updates.
  - Real-world: Transforming API responses into view models safely.
- **5. DOM manipulation and events** — querySelector, listeners, delegation and XSS-safe textContent.
  - Real-world: Admin dashboards rendering user data without innerHTML injection.
- **6. Async JS: callbacks, Promises, async/await** — The event loop, microtasks, error propagation and Promise.all.
  - Real-world: Loading dashboard widgets in parallel with per-widget failure isolation.
- **7. Fetch, timeouts and retries** — AbortController, backoff retries and response validation.
  - Real-world: Payment status polling that neither hangs nor hammers an API.
- **8. Timers, debounce and throttling** — setTimeout/setInterval pitfalls and input-rate limiting.
  - Real-world: Search-as-you-type that fires one request per pause, not per keystroke.
- **9. Modules (ESM) and imports** — Named/default exports, barrel files and tree-shaking friendliness.
  - Real-world: Large SPAs split into lazy-loaded feature bundles.
- **10. Closures and scope patterns** — Factory functions, privacy via closures and memoisation.
  - Real-world: Memoised selectors and debounce utilities.
- **11. Classes and prototypes** — Constructor functions, the prototype chain and when classes help vs hurt.
  - Real-world: Modelling domain entities shared across a component library.
- **12. Error handling and debugging** — try/catch, custom errors, source maps and Chrome DevTools workflow.
  - Real-world: Tracing a production-only bug from minified stack traces.
- **13. JSON, storage and state persistence** — localStorage/sessionStorage limits, JSON pitfalls and schema checks.
  - Real-world: Offline drafts and auth-token handling (never store secrets client-side).
- **14. Testing JS: Vitest/Jest + TDD** — Unit tests for pure logic, mocking fetch, and Given/When/Then specs.
  - Real-world: CI gates preventing a pricing regression reaching checkout.
- **15. Regex and string processing** — Patterns, capture groups and safe input validation.
  - Real-world: Parsing support-ticket IDs and validating postcodes server-side too.
- **16. Dates, numbers and Intl** — Timezone traps, floating point money math and Intl formatting.
  - Real-world: Invoices displayed correctly in 40 locales/currencies.
- **17. Performance: memory and rendering** — Avoiding leaks, requestAnimationFrame, and measuring with Performance API.
  - Real-world: A 60fps chart dashboard that does not leak on route changes.
- **18. Security: XSS, CSRF, secrets in JS** — Never innerHTML untrusted data, CSP headers, and no secrets in bundles (OWASP).
  - Real-world: User-generated content rendered safely in a CMS.
- **19. Design patterns in JS** — Module, observer/pub-sub, strategy and dependency injection.
  - Real-world: Feature flags and analytics event dispatching.
- **20. Tooling: npm, bundlers, linting** — package.json scripts, ESLint/Prettier and lockfiles for reproducibility.
  - Real-world: A team shipping identical builds from clean clones.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
