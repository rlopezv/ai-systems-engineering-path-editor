# Branch Plan

## Permanent branches

- `main`
- `editorial-dev`

## Phase branches

- `phase/migration`
- `phase/alignment`
- `phase/stabilization`
- `phase/enrichment`
- `phase/labs`
- `phase/editorial-graph`

## Recommended workflow

1. Create `editorial-dev` from the repository root state.
2. Create one `phase/*` branch from `editorial-dev`.
3. Complete the scope of the phase.
4. Validate the phase using `reports/phase-validation/*.md`.
5. Merge back into `editorial-dev`.
6. Publish from `editorial-dev` when appropriate.
