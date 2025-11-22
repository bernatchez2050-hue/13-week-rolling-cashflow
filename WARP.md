# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Repository status

- As of 2025-11-22, this Git repository has no commits (`git status` reports "No commits yet") and no detectable project files in the working tree.
- There is currently no `README.md`, package/manifest file (e.g. `package.json`, `pyproject.toml`, `requirements.txt`), or test configuration to infer build, lint, or test commands from.

## Guidance for future Warp instances

Once this repository contains actual project files, update this `WARP.md` with:
- The concrete build, lint, and test commands taken from the project's tooling (e.g. from `README.md`, `package.json` scripts, `Makefile`, or language-specific tooling).
- A brief, high-level architecture overview based on the real directory structure (only the important modules and how they interact, not a full file listing).
- Any project-specific AI/coding guidelines from files such as `CLAUDE.md`, `.cursor/rules/*`, `.cursorrules`, `.github/copilot-instructions.md`, or other docs.

Until then, there are no project-specific rules, commands, or architecture details for Warp to follow beyond standard behavior.
