---
name: handoff
description: Preserve the current work for a successor with a private handoff, manually or with an available handoff tool.
---

# Handoff

Use `/act101-skills:handoff` when the operator asks for a handoff. A lead may also invoke it at a context threshold. Preserve the work, not the conversation. This skill also works without a tool server, a turn count, or tmux. Do not clear the session or send keys yourself.

Collect the current state from the operator's instructions and durable evidence. Do not include secrets or the transcript. Distinguish instructions and permissions from assumptions. Do not add authority. For each item with nothing to report, state that explicitly. Include evidence references rather than copied tool output. Separate checks that passed, failed, and were not run.

## Write the handoff

When `zygo handoff-file` is available, send one UTF-8 JSON object on standard input. Use these string fields: `goal`, `done`, `constraints`, `permissions`, `decisions`, `assumptions`, `repository`, `branch`, `changes`, `checks`, `duties`, `blockers`, `questions`, `next_action`, and `graph_reentry`. In `graph_reentry`, name the program, skill and reentry point when a work graph is in use. State that a clear ends the current execution run and that the successor must reenter the skill and verify saved state. If no graph is in use, say so.

The writer derives the current main session identity and writes the complete file privately under `ZYGO_SESSION_DIR`; it returns JSON with `path`, `session_id`, and `nonce`. Do not supply an identity or nonce to the writer. If the session directory is missing or unsafe, or the command fails, report that the handoff could not be saved. Do not write to the checkout or a shared temporary path as a fallback.

If the writer is unavailable, provide the same fields as plain text for the operator to save in a private file. Do not include secrets or the transcript. Do not claim a file was saved.

## Continue

If the writer succeeded and an MCP handoff tool is available, an automatic handoff is optional. Call it only with the exact `session_id` and `nonce` returned by that writer, and no other values. If it returns `pending`, end the turn immediately. Do not retry. Do not use terminal automation or send keys.

If the tool returns `manual` or `rejected`, or is missing, explain the safe manual steps. If the file was saved, report its returned path. Ask the operator to verify the file, use `/clear` manually, read the file in the new conversation, verify the workspace, duties and saved state, then continue with the next action. Alternatively, the operator can give the file to a separate agent. Creating the file does not itself clear or resume a session.
