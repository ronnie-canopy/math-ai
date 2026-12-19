# AGENTS.md

This repository's working rules are in [CLAUDE.md](CLAUDE.md); they apply to every AI model, not only Claude.
Read it and README.md first.

RD works with several AI models in turn. The handoff file between them is
[notes/next-directions.md](notes/next-directions.md): read it (and its log at the end) at the start of a session,
review the previous model's uncommitted changes (`git status`, `git diff`), and add a dated log entry at the end
(what changed, what was checked, what is unverified, the next step). Commit or push only when RD asks.
