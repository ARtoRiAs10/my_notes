# Notes — Docker Practice

## Subtopics
- Containers vs VMs mental model
- Dockerfile authoring best practices
- Multi-stage builds
- BuildKit and layer caching
- Running and inspecting containers
- Volumes and bind mounts
- Networking: bridge, host, custom networks
- Docker Compose for local stacks
- Environment and secrets handling
- Users, capabilities and rootless
- Healthchecks and graceful shutdown
- Image registries and tagging
- Scanning and SBOM (Trivy/Syft)
- Resource limits and observability
- Compose for production-shaped staging
- Debugging build failures
- Capstone: containerise a Python API + DB

## Code example
See the `Docker_practice` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Containers vs VMs mental model: Explaining to ops why a container is not a tiny VM.
- Dockerfile authoring best practices: Images that rebuild in seconds and scan clean.
- Multi-stage builds: A 900MB dev image shipping as 80MB in production.
- BuildKit and layer caching: CI builds reusing layers across jobs safely.
- Running and inspecting containers: Debugging a crashed container from logs and inspect output.
