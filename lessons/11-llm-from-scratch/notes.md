# LLM From Scratch — essential notes

Repo topic: `LLM_from_Scratch` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Foundations: tokens, embeddings, probability** — Tokenisation trade-offs (BPE), embedding geometry and why next-token prediction works.
  - Real-world: Search ranking and autocomplete engines built on the same maths.
- **2. Attention from scratch** — Scaled dot-product attention, multi-head splitting and causal masking in pure Python.
  - Real-world: Reading any transformer paper/code without black-box fear.
- **3. Positional encoding and RoPE** — Sinusoidal vs rotary embeddings and length extrapolation behaviour.
  - Real-world: Long-context features customers actually notice.
- **4. The transformer block** — Residual streams, LayerNorm placement and MLP blocks assembled end to end.
  - Real-world: Debugging a production model's layer-by-layer behaviour.
- **5. Training a tiny language model** — Char/word-level n-gram + tiny transformer training on CPU with a real loss curve.
  - Real-world: A demo model trainable on a laptop that still generates text.
- **6. Optimisation: Adam, schedules, clipping** — Why AdamW + warmup + clipping stabilise LM training.
  - Real-world: Training runs that converge instead of diverging at step 400.
- **7. Scaling laws and compute budgeting** — Chinchilla-style reasoning: params vs tokens vs FLOPs trade-offs.
  - Real-world: Planning a training budget a CFO can approve.
- **8. Pretraining pipeline** — Data cleaning, dedup, packing sequences and checkpoint discipline at chapter scale.
  - Real-world: Web-scale corpora turned into clean training tokens safely.
- **9. SFT: instruction tuning** — Chat-formatted data, masking loss to answers only, and template discipline.
  - Real-world: Base models made helpful without destroying knowledge.
- **10. RLHF and DPO** — Preference pairs, reward modelling concepts and direct preference optimisation in miniature.
  - Real-world: Aligning a small model toward 'helpful, harmless' measurably.
- **11. Distillation: teacher-student** — Temperature softened logits, KL loss and capacity-gap rules (teacher logits → student).
  - Real-world: A 70B teacher's behaviour compressed into a 1B student on a phone.
- **12. Quantisation and inference** — INT8/INT4 concepts, KV-cache memory math and greedy vs sampling decoding.
  - Real-world: The same model answering 4x more requests on one GPU.
- **13. Evaluation: perplexity and beyond** — Held-out loss, harness-style tasks and failure analysis slicing.
  - Real-world: Knowing a 'better' checkpoint is actually better, per slice.
- **14. SWE-style agentic evaluation** — Repo-level tasks: issue→patch→test loops scored by hidden tests, not vibes.
  - Real-world: Coding agents graded the way SWE-bench grades them.
- **15. Safety, data rights and licences** — Dataset licences, PII scrubbing, memorisation risks and model cards.
  - Real-world: Models you may legally ship, documented for auditors.
- **16. Capstone pipeline** — Assemble pretrain→SFT→distill→DPO→eval into one reproducible run with configs.
  - Real-world: A new small LLM produced end to end by the pipeline in pipelines/.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
