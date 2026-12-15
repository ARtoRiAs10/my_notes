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
