# PyTorch Practice — essential notes

Repo topic: `pytorch_practice` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Tensors: creation, dtypes, devices** — CPU/GPU tensors, views vs copies and dtype discipline.
  - Real-world: Models that run on a laptop in dev and a GPU in prod identically.
- **2. Autograd computational graphs** — requires_grad, backward() and graph freeing pitfalls.
  - Real-world: Training loops that update the right parameters, measurably.
- **3. nn.Module anatomy** — Layers as modules, parameters/buffers and state_dict loading.
  - Real-world: Reusable blocks assembled into production architectures.
- **4. Common layers: Linear, Conv, Embedding** — Shapes math for Linear/Conv2d/Embedding and when each applies.
  - Real-world: Vision/NLP backbones sized correctly before training starts.
- **5. Activations, normalisation, dropout** — ReLU/GELU, BatchNorm vs LayerNorm and eval-mode pitfalls.
  - Real-world: Models whose train/val behaviour actually matches.
- **6. Loss functions and metrics** — CrossEntropy/MSE, reduction modes and metric traps.
  - Real-world: Classification services judged on the metric users feel.
- **7. Optimizers and LR schedules** — SGD/AdamW, warmup+cosine schedules and weight decay honesty.
  - Real-world: Training runs that converge in budget, reproducibly.
- **8. Datasets and DataLoaders** — Map-style vs iterable datasets, collate functions and workers.
  - Real-world: Pipelines feeding GPUs without starving them on I/O.
- **9. Training loop fundamentals** — Zero-grad/forward/loss/backward/step order and clipping.
  - Real-world: The canonical loop every teammate can debug at 2am.
- **10. Validation, checkpointing, early stopping** — Saving best weights, resume-from-checkpoint correctness.
  - Real-world: A week-long run recoverable after a cluster preemption.
- **11. Transfer learning and fine-tuning** — Freezing backbones, discriminative LRs and head warming.
  - Real-world: Shipping a domain model fine-tuned from a public checkpoint.
- **12. Mixed precision and GradScaler** — AMP autocast benefits and loss-scale pitfalls.
  - Real-world: 2x throughput on the same GPU bill.
- **13. torch.compile and performance** — Compile modes, recompilation guards and benchmarks.
  - Real-world: Inference services with measured—not hoped—latency wins.
- **14. Distributed fundamentals (DDP survey)** — Data parallel replicas, gradient sync and NCCL basics.
  - Real-world: Scaling training from one GPU to a node honestly.
- **15. ONNX export and serving** — Tracing/scripting, dynamic axes and runtime parity checks.
  - Real-world: Models deployed outside Python with verified outputs.
- **16. Reproducibility and experiment tracking** — Seeds, deterministic flags and MLflow/W&B run records (see LLM repo).
  - Real-world: Results a reviewer can reproduce from the commit hash.
- **17. Debugging training failures** — Vanishing gradients, NaNs, LR finder and data-leak checks.
  - Real-world: Runs diagnosed in hours instead of burned GPU-days.
- **18. Capstone: image classifier end-to-end** — Dataset→train→eval→export→serve with tests and a model card.
  - Real-world: A complete, shippable PyTorch project.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
