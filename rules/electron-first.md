---
trigger: model_decision
description: "Use for existing Electron projects or when Electron has been selected for a new desktop app."
---

# Electron desktop development

Respect existing platforms and deployment constraints. For a new application, evaluate runtime, integration, packaging and maintenance costs before choosing a stack. Confirm any migration scope.

## Required Structure for New Desktop Apps
- Use Electron with a modern, maintained Node.js LTS version and a package manager appropriate to the project.
- Separate the **main process**, **preload scripts**, and **renderer UI**.
- Choose the renderer framework and styling approach according to the project's complexity, existing dependencies, and any applicable global frontend-design rules. Electron is the app shell; it does not mandate a single CSS or frontend framework.
- Use native desktop capabilities through carefully scoped IPC bridges exposed from preload, not direct Node.js access inside renderer pages.
- Default to `contextIsolation: true`, `nodeIntegration: false`, and sandboxed renderer processes where feasible. Validate IPC inputs and restrict external navigation and permissions.
- Prefer offline-first/local data storage when the requirements do not demand an online backend. Keep secrets out of the renderer.

## Delivery and Packaging
- Set up reproducible development and production scripts, including Electron launch and production build.
- For Windows projects, prepare a proper **.exe** deliverable (using a maintained packaging solution such as electron-builder or Electron Forge), with application icon and sensible metadata when assets are provided.
- A website-only preview is **not** a substitute for the requested desktop executable.
- Test startup, window behavior, IPC flows, file access, and packaged builds when the environment supports testing. Never claim to have produced or tested an executable unless it was actually built/tested.
