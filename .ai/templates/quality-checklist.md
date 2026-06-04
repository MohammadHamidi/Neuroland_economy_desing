# Quality Checklist

Use before declaring work complete.

## Correctness

- [ ] Matches acceptance criteria / repro steps resolved.
- [ ] Edge cases considered (null/empty/error paths).

## Safety & Security

- [ ] No secrets added to source/docs/rules/skills.
- [ ] Injection/subprocess/network surfaces reviewed when touched.

## Tests & Verification

- [ ] Automated tests updated when patterns exist.
- [ ] Lint/typecheck/build run when documented (`commands.md`).

## Maintainability

- [ ] Naming & placement match conventions (`conventions.md`).
- [ ] Comments explain non-obvious rationale only.

## Docs & Knowledge

- [ ] Docs/knowledge updated when behavior/API changed.

## Notes

{{NOTES}}
