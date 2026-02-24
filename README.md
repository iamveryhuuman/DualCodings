# 🧠 Project Brain: Dual-Coding Environment

A persistent, Dockerized development environment designed to maintain state and context across different AI models (Gemini, Claude, GPT) and devices.

## 🚀 Quick Start (Linux Server)

```bash
git clone https://github.com/iamveryhuuman/DualCodings project-brain
cd project-brain
chmod +x setup.sh && ./setup.sh
```

## 🏗️ Architecture

- **Dockerized Dev Env:** A stable Ubuntu-based environment with read-only access to your server's media and configuration.
- **Context Layer (`.context/`):** The "Save Game" for your project.
  - `SNAPSHOT.md`: Current task and short-term memory.
  - `MEMORIES.md`: Long-term architectural decisions and project rules.
  - `ROADMAP.md`: High-level milestones.
- **Automation:** 
  - Git hooks automatically update the context snapshot on every commit.
  - `ctx` CLI tool for manual state management.

## 🤖 AI Interoperability

This project is designed to be shared between different AI models. 

1. **Bootstrap:** When starting a new chat, tell the AI to read `GEMINI.md` or `CLAUDE.md`.
2. **Handover:** When you're done with a session, run `ctx handover` and paste the output into the next AI chat.
3. **Synchronization:** Always `git commit` and `git push` to keep the context updated across different machines.

## 🛠️ CLI Tool (`ctx`)

- `ctx status`: View the current project state.
- `ctx checkpoint "message"`: Manually update the last task.
- `ctx handover`: Generate a prompt for the next AI session.

## 🛡️ Safety

The `docker-compose.yaml` mounts your media and server config folders with the `:ro` (Read-Only) flag. No AI agent or script in this environment can modify or delete your host server's primary data.
