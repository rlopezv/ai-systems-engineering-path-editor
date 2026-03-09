#!/usr/bin/env bash
set -euo pipefail

git checkout -b editorial-dev || git checkout editorial-dev

git checkout editorial-dev
git checkout -b phase/migration || git checkout phase/migration

git checkout editorial-dev
git checkout -b phase/alignment || git checkout phase/alignment

git checkout editorial-dev
git checkout -b phase/stabilization || git checkout phase/stabilization

git checkout editorial-dev
git checkout -b phase/enrichment || git checkout phase/enrichment

git checkout editorial-dev
git checkout -b phase/labs || git checkout phase/labs

git checkout editorial-dev
git checkout -b phase/editorial-graph || git checkout phase/editorial-graph
