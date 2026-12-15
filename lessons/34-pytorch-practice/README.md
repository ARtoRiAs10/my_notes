# Notes — PyTorch Practice

## Subtopics
- Tensors: creation, dtypes, devices
- Autograd computational graphs
- nn.Module anatomy
- Common layers: Linear, Conv, Embedding
- Activations, normalisation, dropout
- Loss functions and metrics
- Optimizers and LR schedules
- Datasets and DataLoaders
- Training loop fundamentals
- Validation, checkpointing, early stopping
- Transfer learning and fine-tuning
- Mixed precision and GradScaler
- torch.compile and performance
- Distributed fundamentals (DDP survey)
- ONNX export and serving
- Reproducibility and experiment tracking
- Debugging training failures
- Capstone: image classifier end-to-end

## Code example
See the `pytorch_practice` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Tensors: creation, dtypes, devices: Models that run on a laptop in dev and a GPU in prod identically.
- Autograd computational graphs: Training loops that update the right parameters, measurably.
- nn.Module anatomy: Reusable blocks assembled into production architectures.
- Common layers: Linear, Conv, Embedding: Vision/NLP backbones sized correctly before training starts.
- Activations, normalisation, dropout: Models whose train/val behaviour actually matches.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

PyTorch Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using PyTorch Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

