# Architectural Wisdom & Long-term Memory

## Project Principles
- **Read-Only Server access:** Never delete or modify files in `/media` or `/server-config`.
- **Git-First Context:** Use Git hooks or commit messages to update context.
- **Single Source of Truth:** All project context belongs in `.context/`.
- **Model Agnostic:** Write Markdown that is clear to both Gemini and Claude.

## Architecture Decisions (ADR)
- **ADR-001:** Use Docker for the dev environment to ensure consistency between server and local.
- **ADR-002:** Store memory in Markdown for human and AI readability.
- **ADR-003:** Mount host paths using `:ro` (Read-Only) to prevent accidental data loss on the server.
- **ADR-004:** Automate context updates using Git `post-commit` hooks and the `ctx` CLI.

## Tooling
- **ctx**: A CLI tool for context management.
  - `ctx status`: View current snapshot.
  - `ctx checkpoint "msg"`: Manually save progress.
  - `ctx handover`: Generate handover prompt for other AIs.
- **Git Hooks**: The `post-commit` hook automatically runs `ctx checkpoint` with the commit message.

## Context Schema
- **SNAPSHOT.md**: Short-term status. Updated daily/per-task.
- **MEMORIES.md**: Long-term rules. Updated when a new architecture decision is made.
- **ROADMAP.md**: High-level goals. Updated when a milestone is reached.
