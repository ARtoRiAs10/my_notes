# React Practice — essential notes

Repo topic: `react` · 18 lessons · full lessons live in that repo.

## Topics
- **1. React mental model and JSX** — Declarative UI from state, components as functions of props/state.
  - Real-world: Dashboards re-rendering only the changed widget, not the page.
- **2. Components, props and composition** — Small composable components, children patterns and keys.
  - Real-world: A design system where ProductCard composes in listings and carts.
- **3. State: useState and state colocation** — Local vs lifted state, immutable updates and derived state pitfalls.
  - Real-world: A checkout form whose fields validate independently.
- **4. Effects: useEffect done right** — Dependencies, cleanup, AbortController and avoiding effect chains.
  - Real-world: Data fetching that cancels stale requests on fast navigation.
- **5. Refs, uncontrolled patterns and DOM** — Mutating DOM sparingly, measuring and focusing imperatively.
  - Real-world: File inputs and canvas charts embedded in React.
- **6. Lists, keys and performance** — Stable keys, memoisation boundaries and virtualized lists.
  - Real-world: A 10k-row admin table that stays at 60fps while scrolling.
- **7. Forms and controlled inputs** — Controlled components, validation timing and accessibility.
  - Real-world: Signup flows with inline errors announced to screen readers.
- **8. Context and prop drilling** — Context for theme/auth, and its re-render costs.
  - Real-world: Theme and current-user propagation without prop spaghetti.
- **9. Custom hooks** — Extracting reusable logic (useFetch, useDebounce) with typed contracts.
  - Real-world: Every list page sharing one tested data-fetching hook.
- **10. Routing with React Router** — Nested routes, loaders, params and scroll restoration.
  - Real-world: A docs site with deep-linkable pages and route-level code splitting.
- **11. Code splitting and lazy loading** — React.lazy/Suspense route bundles and skeleton states.
  - Real-world: Cutting initial JS so LCP stays under 2.5s on 4G.
- **12. Testing React: RTL + TDD/BDD** — Testing Library queries by role/label, user-event journeys.
  - Real-world: CI catching an inaccessible button before users do.
- **13. Accessibility in React** — Semantic HTML, focus management, aria-live and keyboard flows.
  - Real-world: WCAG 2.2 AA compliance for a public-sector portal.
- **14. State management patterns** — useReducer, Zustand/Redux candidates and server-state (TanStack Query).
  - Real-world: Cart + server cache without duplicating source of truth.
- **15. Error boundaries and Suspense** — Catching render errors per-region with fallbacks and retry.
  - Real-world: One broken widget cannot white-screen the whole dashboard.
- **16. Performance: memo, profiler, bundle analysis** — React.memo/useMemo/useCallback correctly, Profiler and bundle budgets.
  - Real-world: Fixing INP > 200ms on an interactions-heavy editor.
- **17. Security in React frontends** — Escaping by default, dangerous HTML audit, CSP and token storage.
  - Real-world: Rendering CMS rich text without XSS holes.
- **18. Vite + production builds** — Build tooling, env variables (never secrets) and preview/deploys.
  - Real-world: One-command preview builds that match production exactly.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
