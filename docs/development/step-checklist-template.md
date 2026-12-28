# Step Checklist Template

Copy this block into development-log.md for every step.

## YYYY-MM-DD — Phase X, Step X.Y: <title>
Status: PLANNED | IMPLEMENTED | TESTED | VERIFIED | COMPLETED

### Files
- New:
- Modified:
- Deleted:

### Quality gates (paste real output, never assume)
- [ ] pytest -q            -> result:
- [ ] ruff check .         -> result:
- [ ] mypy src             -> result:
- [ ] import check (python -c "import gt_city") -> result:
- [ ] smoke run (python -m gt_city) -> result:   (if step has runtime code)
- [ ] manual checks:                              (if step has visible behavior)

### Evidence
- Commands run and key output lines:
- Performance numbers (if relevant): FPS, frame time, GPU renderer string

### Known limitations

### Git
- Commit message:
- Commit hash:

### Next step

Rules:
- A gate not run is marked "NOT RUN", never left ticked.
- A step is COMPLETED only when every applicable gate has real evidence.
- Gates that do not apply yet (e.g. before Phase 1) are marked "N/A" with a reason.
