# ADR-0001: Packaging tool for Linux and Windows builds

Status: ACCEPTED (Option C — decide after evidence)
Date proposed: 2026-12-28 | Date accepted: 2026-12-28

## Context
The master prompt specifies PyInstaller + Inno Setup. Research found:
- Panda3D ships its own packaging tools (build_apps / bdist_apps, setuptools
  plug-ins) that can produce Windows, Linux and macOS binaries from one machine,
  and can create an NSIS-based Windows installer.
- Community reports show PyInstaller + Panda3D needs manual work (e.g. missing
  Panda3D config files at startup); Panda3D maintainers point users to build_apps.
- PyInstaller does not cross-compile: a Windows .exe must be built on Windows.
- Inno Setup is a Windows tool, so the Windows installer requires a Windows
  machine (or a Windows CI runner).

## Options
A. PyInstaller (as specified) + Inno Setup.
B. Panda3D build_apps for both platforms from Ubuntu.
C. Defer: run a packaging spike for both tools after Phase 2, then decide.

## Decision
Option C. After Phase 2 (window + fixed-step loop + one model loads), run a
packaging spike that builds the same app with PyInstaller and with build_apps
on Ubuntu, and records for each: build success, startup success, config/plugin
issues, output size, steps required for Windows.
A follow-up ADR (ADR-000X) will record the final tool choice.
Until then, PyInstaller remains the specified default in the master prompt.

## Consequences
- No packaging configuration is created before the spike.
- Spike added to the roadmap between Phase 2 and Phase 3 (Step 2.X).
- Packaging CI workflows wait until the app builds reliably.
