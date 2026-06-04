# Conventions

Universal baseline—override with repo-specific facts as they are confirmed.

## Naming

- {{NAMING_CONVENTION_TODO}}

## Structure

- {{STRUCTURE_TODO}}

## Testing

- All meaningful behavior changes include automated tests **when the repository already supports testing**.
- Prefer fast unit tests; add integration tests when boundaries warrant.

## Documentation

- User-visible behavior/API changes update docs and/or `.ai/knowledge/` in the same change-set when practical.

## Code review

- Prefer small, reviewable diffs; separate refactors from behavior changes unless tightly coupled.

## Formatting & lint

- Follow repository configs (`eslint`, `ruff`, `gofmt`, etc.) once identified—record commands in `commands.md`.
