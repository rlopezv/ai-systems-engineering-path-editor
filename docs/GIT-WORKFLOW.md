# Git Workflow

## Branch model

```text
main
editorial-dev
phase/*
```

## Create editorial-dev

```bash
git checkout -b editorial-dev
```

## Create a phase branch

```bash
git checkout editorial-dev
git checkout -b phase/migration
```

## Merge back

```bash
git checkout editorial-dev
git merge phase/migration
```

## Recommended rule

Do not work directly on `main`.
Work on `phase/*`, then merge into `editorial-dev`.
