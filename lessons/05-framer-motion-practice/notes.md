# Framer Motion Practice — essential notes

Repo topic: `Framer-motion_Practice` · 15 lessons · full lessons live in that repo.

## Topics
- **1. Framer Motion install and core API** — motion components, animate/initial/exit props and variants.
  - Real-world: Page transitions that explain navigation instead of shocking users.
- **2. Animation props: transform and opacity** — Animating only compositor-friendly properties to keep 60fps.
  - Real-world: Cards sliding/fading without layout thrash on mobile.
- **3. Variants and staggered orchestrations** — Variant labels propagating through trees and staggerChildren timing.
  - Real-world: List items entering in sequence in a results-first search UI.
- **4. Gestures: hover, tap, focus, drag** — whileHover/whileTap feedback and drag constraints with momentum.
  - Real-world: Drag-to-reorder kanban columns with drop previews.
- **5. Layout animations and layoutId** — Shared-element transitions and FLIP layout shifts.
  - Real-world: Filter tabs where the underline glides between options.
- **6. AnimatePresence and exit animations** — Unmount choreography for modals, toasts and route changes.
  - Real-world: Deleting a cart row animates out instead of vanishing.
- **7. Scroll-based animations** — useScroll/useTransform parallax and in-view triggers (whileInView).
  - Real-world: A marketing page whose hero parallax respects reduced-motion.
- **8. Spring physics and transitions** — Stiffness/damping/mass tuning vs duration-based tweens.
  - Real-world: Drawer sheets that feel physical on touch devices.
- **9. Reduced motion and accessibility** — MotionConfig reducedMotion and useReducedMotion fallbacks.
  - Real-world: Vestibular-safe interfaces meeting WCAG motion guidance.
- **10. Performance budgets** — LazyMotion + m components, bundle size and transform-only rules.
  - Real-world: Keeping animation cost out of the critical bundle (INP < 200ms).
- **11. Server/Client boundaries in Next.js-style apps** — Marking animated leaves as client components only.
  - Real-world: Streaming server-rendered pages with small animated islands.
- **12. SVG path animations** — pathLength drawing, icon morphs and stroke animations.
  - Real-world: Onboarding checkmarks that draw themselves on success.
- **13. Micro-interactions** — Button press, toggle switches and like-button bursts.
  - Real-world: Immediate tactile feedback on every primary action.
- **14. Testing animated components** — Reduced-motion test modes and visual regression baselines.
  - Real-world: CI ensuring a motion change did not break layout.
- **15. Design tokens for motion** — Duration/easing scales shared with the design system.
  - Real-world: Consistent 150/250/400ms motion language across product.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
