# High-Level Roadmap

## Milestone 1: Environment Setup (In Progress)
- [x] Create project structure.
- [x] Configure Docker environment.
- [x] Define Context Protocol.
- [ ] Deploy to Linux Home Server.
- [ ] Verify read-only access to media.

## Milestone 2: Automation & Git Hooks (Done)
- [x] Create `ctx` CLI tool (Python).
- [x] Implement Git post-commit hook for auto-context updates.
- [x] Implement `ctx checkpoint` for manual state saves.
- [x] Integrate tool installation into `setup.sh`.

## Milestone 3: AI Integration & Refinement (Next)
- [x] Create `GEMINI.md` and `CLAUDE.md` boot instructions.
- [ ] Perform a live "Handover" test between Gemini and Claude.
- [ ] Add `ctx status` check to the AI boot process.
- [ ] Refine context schemas based on test results.

## Milestone 4: Deployment & Verification
- [ ] SSH into Linux server and clone repository.
- [ ] Run `setup.sh` and verify container status.
- [ ] Confirm read-only mounts for /media and /server-config.
- [ ] Perform first `ctx status` check on the server.

## Milestone 4: Long-term Maintenance
- [ ] Add auto-archiving for old context.
- [ ] Implement search/indexing for `MEMORIES.md`.
