# Skills

Independent source repository for development workflow skills.

## Public export

The private source retains historical handoff records in `tests/historical-handoff/`. Exclude that directory from the public export. Export the sanitized tracked files into a new repository without private Git history; do not push the private source branch or its history to the public repository.

## Local plugin updates

Test installation, updates, rollback and removal in an isolated configuration before changing a shared installation. Check the installed plugin version and files, and verify that unrelated application binaries and settings remain unchanged. A local test does not establish that a remote marketplace update or an interactive skill invocation works.
