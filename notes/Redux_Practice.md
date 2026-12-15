# Redux Practice — essential notes

Repo topic: `Redux_Practice` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Redux mental model** — Single store, actions, reducers and unidirectional data flow.
  - Real-world: Predictable cart state shared by header, page and drawer.
- **2. Actions and action creators** — Typed action shapes and serialisable payloads only.
  - Real-world: Analytics middleware seeing every meaningful user intent.
- **3. Reducers and immutable updates** — Immer co-location, draft mutations and structural sharing.
  - Real-world: Todo/order lists updated without accidental mutation bugs.
- **4. combineReducers and slice design** — Feature slices with clear ownership and selectors.
  - Real-world: Auth, cart and notifications evolving in separate teams.
- **5. Redux Toolkit (RTK) essentials** — configureStore, createSlice and RTK Query rationale.
  - Real-world: Boilerplate-light stores that still enforce serialisability.
- **6. Selectors and memoisation** — reselect-style derived data and avoiding render storms.
  - Real-world: Filtered product lists recomputed only when inputs change.
- **7. Middleware and thunk patterns** — Async thunks vs listeners, cancellation and optimistic updates.
  - Real-world: Checkout that optimistically clears the cart, rolls back on failure.
- **8. RTK Query** — Cache tags, polling, optimistic mutations and endpoints from OpenAPI.
  - Real-world: Server cache with automatic invalidation after mutations.
- **9. DevTools and time-travel debugging** — Redux DevTools, action logging and replaying bug reports.
  - Real-world: Reproducing a user's exact state sequence from a support ticket.
- **10. Testing reducers, thunks and selectors** — Pure reducer tests, mock stores and Given/When/Then flows.
  - Real-world: CI proof that a discount rule cannot overcharge.
- **11. Persistence and rehydration** — Selective persist, versioned migrations and secret exclusion.
  - Real-world: A cart surviving refresh without persisting auth tokens.
- **12.  normalised state shape** — Entities, foreign keys in store and denormalising at selectors.
  - Real-world: Chat threads referencing messages without duplication.
- **13. Anti-patterns** — Non-serialisable state, god-reducers, business logic in components.
  - Real-world: Finding why a store grew to 400ms re-renders.
- **14. Migration JS -> RTK + TS** — Incremental slice extraction and typed dispatch/hooks.
  - Real-world: Modernising a legacy store without freezing feature work.
- **15. Security and correctness** — Never store secrets in Redux, validate persisted state on rehydrate.
  - Real-world: A tampered localStorage cart cannot mint discounts server-side.
- **16. Performance: subscriptions and batching** — useSelector equality, subscription optimisation and INP budgets.
  - Real-world: Header badge updates that do not re-render the whole shell.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
