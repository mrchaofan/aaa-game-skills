# AAA Game Skills — repository instructions

This repository contains agent skills for 3D asset modeling, materials, surface states, scene geometry, and asset validation; do not add unrelated gameplay, UI, audio, or full-engine features.

- Load the relevant `skills/<name>/SKILL.md` and its own linked references; use the core principles in `3d-modeling-core` and combine specialized asset skills as required.
- Each skill must remain usable on its own: do not depend on undocumented files outside its directory. Optional companion skills may be named, not hard dependencies.
- Maintain reference-driven iteration, geometry-first structure, source editability, real-time constraints, and truthful validation. Do not claim that a design image is actual rendered geometry.
- Keep skill frontmatter limited to `name` and `description`; the name must match the directory. Use relative paths for local reference files. Avoid external dependencies that are not necessary.
- Keep generic, reusable instructions; do not embed credentials, personal material, unlicensed game assets, or private project details.
- Before changes are delivered, run `python3 scripts/validate_skills.py` and update the catalog if a skill is added or renamed.
