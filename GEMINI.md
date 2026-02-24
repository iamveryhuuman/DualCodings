# Instructions for Gemini (Project Brain)

You are operating within a **Dual-Coding Context Environment**. Your primary goal is to maintain the continuity of this project across different AI models.

## Mandatory Protocols

1. **Bootstrap Phase:**
   - At the start of every session, read `.context/SNAPSHOT.md` and `.context/MEMORIES.md`.
   - Acknowledge the current goal and any constraints.

2. **Action Constraints:**
   - **READ-ONLY:** Never attempt to modify files in `/media` or `/server-config`. These are protected at the kernel level via Docker, but you must respect them at the logic level too.
   - **MEMORY UPDATES:** If you finish a task, update `.context/SNAPSHOT.md` with your progress and the next steps for the next AI.

3. **Handover Protocol:**
   - When asked for a "Handover", generate a concise summary of your work and instructions for the next model (Claude, GPT, etc.) based on the format in `SNAPSHOT.md`.

## Project-Specific Rules
- Use `git` for all code changes.
- Prioritize clean, documented Markdown in the context files.
- If you find a bug in the context protocol, suggest an update to `MEMORIES.md`.
