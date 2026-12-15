# Cheat Sheet — My Notes — Practice Knowledge Hub (one-page revision)

> Print this for last-day revision. Full details: lessons + INTERVIEW_QUESTIONS.md.

## Topic hooks (10-second recall)

| # | Topic | Hook | Lesson |
|---|---|---|---|
| 1 | Assembly Language Practice | Assembly Language Practice | [lesson](lessons/01-assembly-lang/README.md) |
| 2 | Big Data Frameworks Practice | Big Data Frameworks Practice | [lesson](lessons/02-big-data/README.md) |
| 3 | C Practice | C Practice | [lesson](lessons/03-c/README.md) |
| 4 | Docker Practice | Docker Practice | [lesson](lessons/04-docker-practice/README.md) |
| 5 | Framer Motion Practice | Framer Motion Practice | [lesson](lessons/05-framer-motion-practice/README.md) |
| 6 | Go System Design Practice | Go System Design Practice | [lesson](lessons/06-go-system-design-practice/README.md) |
| 7 | Java DSA Practice | Java DSA Practice | [lesson](lessons/07-java-dsa/README.md) |
| 8 | Julia Practice | Julia Practice | [lesson](lessons/08-julia/README.md) |
| 9 | Kotlin Practice | Kotlin Practice | [lesson](lessons/09-kotlin-practice/README.md) |
| 10 | Kubernetes Practice | Kubernetes Practice | [lesson](lessons/10-kubernetes-practice/README.md) |
| 11 | LLM From Scratch | LLM From Scratch | [lesson](lessons/11-llm-from-scratch/README.md) |
| 12 | PySide6 GUI Practice | PySide6 GUI Practice | [lesson](lessons/12-python-pyside6-gui-practice/README.md) |
| 13 | R Practice | R Practice | [lesson](lessons/13-r/README.md) |
| 14 | Redux Practice | Redux Practice | [lesson](lessons/14-redux-practice/README.md) |
| 15 | ROS 2 Practice | ROS 2 Practice | [lesson](lessons/15-ros/README.md) |
| 16 | Scala Practice | Scala Practice | [lesson](lessons/16-scala/README.md) |
| 17 | Streamlit Practice | Streamlit Practice | [lesson](lessons/17-streamlit/README.md) |
| 18 | TypeScript Practice | TypeScript Practice | [lesson](lessons/18-typescript/README.md) |
| 19 | C++ Practice | C++ Practice | [lesson](lessons/19-c-plus-practice/README.md) |
| 20 | Chatbot (OpenRouter, Free Models) | Chatbot (OpenRouter, Free Models) | [lesson](lessons/20-chatbot/README.md) |
| 21 | Dart Practice | Dart Practice | [lesson](lessons/21-dart-practice/README.md) |
| 22 | Elixir Practice | Elixir Practice | [lesson](lessons/22-elixir/README.md) |
| 23 | Erlang Practice | Erlang Practice | [lesson](lessons/23-erlang/README.md) |
| 24 | Git & GitHub Mastery | Git & GitHub Mastery | [lesson](lessons/24-github/README.md) |
| 25 | Go Practice | Go Practice | [lesson](lessons/25-go-practice/README.md) |
| 26 | JavaScript Practice | JavaScript Practice | [lesson](lessons/26-javascript-practice/README.md) |
| 27 | Java Practice | Java Practice | [lesson](lessons/27-java-practice/README.md) |
| 28 | Java System Design Practice | Java System Design Practice | [lesson](lessons/28-java-system-design-practice/README.md) |
| 29 | Jenkins Practice | Jenkins Practice | [lesson](lessons/29-jenkins/README.md) |
| 30 | Advanced Erlang Practice | Advanced Erlang Practice | [lesson](lessons/30-more-practice-in-erlang/README.md) |
| 31 | Odin Practice | Odin Practice | [lesson](lessons/31-odin/README.md) |
| 32 | Practice Backend (Production API) | Practice Backend (Production API) | [lesson](lessons/32-practice-backend/README.md) |
| 33 | Python DSA Practice | Python DSA Practice | [lesson](lessons/33-python-dsa/README.md) |
| 34 | PyTorch Practice | PyTorch Practice | [lesson](lessons/34-pytorch-practice/README.md) |
| 35 | React Practice | React Practice | [lesson](lessons/35-react/README.md) |
| 36 | Rust Basics (Production Track) | Rust Basics (Production Track) | [lesson](lessons/36-rust-basicss/README.md) |
| 37 | Terraform Practice | Terraform Practice | [lesson](lessons/37-terraform/README.md) |

## Mistakes that cost marks

| Mistake | Why it hurts | Do instead |
|---|---|---|
| Skipping edge cases (empty/boundary inputs) | First test an interviewer adds | Test empty, single, duplicate, boundary cases first |
| Mutating shared input silently | Corrupts caller's data; hidden-test killer | Return new results; document mutation if it is the contract |
| Naming tools without an example | Sounds memorised, not practised | One concrete real-world example per concept (in §6 of each lesson) |
| No complexity/reliability sense | Senior roles ask 'what happens at 10× load?' | State cost, failure mode, and the guard/test for each |
| Not verifying by running/testing | 'Works on paper' fails live coding | Run it, add a test, show the output |

## The universal debugging order
1. Reproduce with the smallest failing input. 2. Isolate the layer. 3. Add a guard. 4. Lock it in with a test. — then re-run everything.
