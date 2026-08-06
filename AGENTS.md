# Agent Instructions for Runbook-Gallery

This repository is maintained with the help of AI agents (Claude, Antigravity, Cursor, etc.).

## Purpose & Architecture

`Runbook-Gallery` provides an API-driven runbook execution engine for operational procedures, automated recovery, and incident response.

## Key Constraints
- Must be API-driven and executable via monitoring alerts or manual triggers.
- Must produce version-controlled execution logs and audit trails.
- Offline-first: uses standard JSON/YAML specifications and shell scripts.

## Conventions
- Maintain conventional commit style (`feat:`, `fix:`, `docs:`, etc.).
- Follow workspace multi-agent coexistence rules described in [`/home/jerry/Repos/AGENTS.md`](../AGENTS.md).
