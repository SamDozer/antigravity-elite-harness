# Optional Codex skill import for Antigravity

This is an additive, offline import from the same user's installed Codex plugins. Run it separately after your normal setup. No remote downloads, plugin registration, hooks, credentials or exam predictor changes. Review the source folders shown in the preview before installing. Only import trusted sources.

From the repository root with Python 3.11 or newer, preview and then apply.

```powershell
python ./import_codex_skills.py
python ./import_codex_skills.py --apply
```

The default destination is `~/.gemini/config/skills`. Use `--dest PATH` to test elsewhere. Restart the host and check skill discovery. Installation verifies file contents, not tool availability. If a skill is already supplied through a separate plugin, check for duplication first.

## Sources and selection

The importer looks under `$CODEX_HOME/plugins/cache` (default `~/.codex/plugins/cache`) for the newest installed numeric version containing each skill. It does not check online for upgrades.

- [Addy Osmani](https://github.com/addyosmani/agent-skills) supplies doubt-driven-development, source-driven-development, observability-and-instrumentation, performance-optimization, context-engineering, ci-cd-and-automation, deprecation-and-migration, documentation-and-adrs and shipping-and-launch.
- [Trail of Bits](https://github.com/trailofbits/skills) supplies property-based-testing.
- [Matt Pocock](https://github.com/mattpocock/skills) supplies grill-me, grill-with-docs and improve-codebase-architecture, plus grilling, domain-modeling and codebase-design. The harness copy of codebase-design is reused when present. Claude-specific Skill tool calls are mapped to sibling instructions.
- [GitNexus](https://github.com/abhigyanpatwari/GitNexus) supplies gitnexus-impact-analysis from `~/.agents/skills`. Connect the GitNexus server and index the project separately before using impact analysis.
- The harness already includes i-have-adhd. Its files stay unchanged.

Missing sources stop the import before writing. Identical copies are skipped. Different existing copies are preserved and reported with exit code 2. Compare those manually. To revert, move only the newly created directories listed during installation outside the skill root. The base installer and export policies remain unchanged.

Run `python test_import_codex_skills.py` for offline fixture tests covering preview, repeated installs, conflict preservation, metadata validation and rollback.
