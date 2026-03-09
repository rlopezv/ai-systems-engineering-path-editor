\
#!/usr/bin/env python3
"""
bootstrap_repo.py (v4)

Create the initial internal repository structure for the AI Systems Engineering project.

This version extends v3 with:
- frontmatter-ready templates for chapter, practice, lab, and section index
- a helper script to create the recommended Git branch structure
- an initial editorial map for the handbook
- stronger editorial graph bootstrap files
- project start checklist and branch docs support

Typical usage:
    python tooling/bootstrap_repo.py --root .
    python tooling/bootstrap_repo.py --root . --with-practices --with-labs --with-editorial-graph
    python tooling/bootstrap_repo.py --root . --with-project-checklist --with-branch-docs --with-editorial-map
    python tooling/bootstrap_repo.py --root . --overwrite
"""

from __future__ import annotations

import argparse
from pathlib import Path
import textwrap

PARTS = [
    ("01-foundations", "Foundations"),
    ("02-system-architecture", "System Architecture"),
    ("03-retrieval-systems", "Retrieval Systems"),
    ("04-data-artifacts-and-fine-tuning", "Data, Artifacts and Fine-Tuning"),
    ("05-evaluation-testing-and-sdlc", "Evaluation, Testing and SDLC"),
    ("06-platform-and-infrastructure", "Platform and Infrastructure"),
    ("07-observability-operations-security-and-governance", "Observability, Operations, Security and Governance"),
    ("08-reference-architectures", "Reference Architectures"),
    ("09-case-studies", "Case Studies"),
    ("10-future", "Future"),
]

SECTION_CONTEXTS = [
    "foundations.ctx.md",
    "system-architecture.ctx.md",
    "retrieval-systems.ctx.md",
    "data-artifacts-and-fine-tuning.ctx.md",
    "evaluation-testing-and-sdlc.ctx.md",
    "platform-and-infrastructure.ctx.md",
    "observability-operations-security-and-governance.ctx.md",
    "reference-architectures.ctx.md",
    "case-studies.ctx.md",
    "future.ctx.md",
]

PHASE_VALIDATION_FILES = [
    "migration.md",
    "alignment.md",
    "stabilization.md",
    "enrichment.md",
    "labs.md",
    "editorial-graph.md",
]

PHASE_BRANCHES = [
    "phase/migration",
    "phase/alignment",
    "phase/stabilization",
    "phase/enrichment",
    "phase/labs",
    "phase/editorial-graph",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Bootstrap the repository structure (v4).")
    parser.add_argument("--root", default=".", help="Target repository root")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing files")
    parser.add_argument("--with-practices", action="store_true", help="Create practices/ structure")
    parser.add_argument("--with-labs", action="store_true", help="Create labs/ structure")
    parser.add_argument("--with-editorial-graph", action="store_true", help="Create editorial graph structure")
    parser.add_argument("--with-project-checklist", action="store_true", help="Create docs/PROJECT-START-CHECKLIST.md")
    parser.add_argument("--with-branch-docs", action="store_true", help="Create docs/BRANCH-PLAN.md and docs/GIT-WORKFLOW.md")
    parser.add_argument("--with-editorial-map", action="store_true", help="Create editorial/knowledge-map.md")
    return parser.parse_args()


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_file(path: Path, content: str, overwrite: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        return
    path.write_text(content, encoding="utf-8")


def root_readme() -> str:
    return textwrap.dedent("""\
    # AI Systems Engineering Repository

    This is the internal editorial repository.

    ## Main directories

    - `manuscript/` — original manuscript
    - `handbook/` — canonical handbook
    - `practices/` — decision guides, patterns, failure modes, playbooks, checklists
    - `labs/` — hands-on labs
    - `editorial/` — editorial knowledge sources
    - `editorial-graph/` — knowledge graph infrastructure and generated artifacts
    - `context/` — reusable context for chapter work
    - `workflows/` — editorial and alignment workflows
    - `tooling/` — scripts
    - `reports/` — validation, mapping, and review artifacts
    - `docs/` — project and process documentation

    ## Recommended branch model

    - `main`
    - `editorial-dev`
    - `phase/*`
    """)


def gitignore() -> str:
    return textwrap.dedent("""\
    reports/
    editorial-graph/generated/
    __pycache__/
    *.pyc
    .DS_Store
    .idea/
    .vscode/
    """)


def handbook_index() -> str:
    lines = [
        "# AI Systems Engineering Handbook",
        "",
        "This repository contains the canonical handbook, practices, labs, and editorial infrastructure.",
        "",
        "## Parts",
        ""
    ]
    for slug, title in PARTS:
        lines.append(f"- [Part — {title}](parts/{slug}/index.md)")
    lines.append("")
    return "\n".join(lines)


def section_index_frontmatter(section_slug: str, part_slug: str, title: str) -> str:
    return textwrap.dedent(f"""\
    ---
    id: {section_slug}-index
    type: section-index
    title: {title}
    section: {section_slug}
    part: {part_slug}
    status: active
    related_chapters: []
    ---

    # {title}

    [🏠 Back to Handbook Index](../../index.md)

    ## Context

    Add section context here.

    ## What This Section Covers

    Add section scope here.

    ## Chapter Overview

    _No chapters listed yet._

    ## How to Read This Section

    Add reading guidance here.
    """)


def workflow_stub(title: str) -> str:
    return textwrap.dedent(f"""\
    # {title}

    ## Goal

    Describe the workflow goal.

    ## Required Context

    - file 1
    - file 2

    ## Prompt Template

    Add prompt template here.
    """)


def editorial_term_file() -> str:
    return textwrap.dedent("""\
    # Terminology

    ## ai-systems-engineering
    Discipline of designing, building, evaluating, deploying, operating, and improving AI systems in production.

    ## retrieval
    Process of finding relevant external information to support model responses.

    ## chunking
    Strategy for splitting source documents into retrievable units.

    ## embeddings
    Vector representations used for semantic similarity and retrieval.
    """)


def editorial_system_model() -> str:
    return textwrap.dedent("""\
    architecture_domains:
      - prompt-systems
      - retrieval-augmented-systems
      - tool-systems
      - workflow-systems
      - agent-systems

    stack_layers:
      - interaction-layer
      - application-layer
      - orchestration-layer
      - prompt-layer
      - retrieval-layer
      - model-layer
      - data-layer
      - infrastructure-layer

    lifecycle_phases:
      - design
      - build
      - evaluate
      - deploy
      - operate
      - improve
    """)


def editorial_graph_config() -> str:
    return textwrap.dedent("""\
    content_roots:
      - handbook
      - practices
      - labs

    accepted_types:
      - chapter
      - section-index
      - engineering-pattern
      - decision-guide
      - failure-mode
      - playbook
      - checklist
      - lab

    relations:
      related_practices: related_to
      related_failure_modes: affected_by
      related_labs: supported_by_lab
      related_chapters: related_to
      implements_practices: implements
      uses_terms: uses_term
      related_terms: uses_term
      source_manuscript: derived_from
    """)


def graph_schema() -> str:
    return textwrap.dedent("""\
    node:
      required:
        - id
        - type
        - title
        - path

      optional:
        - section
        - part
        - status
        - practice_category
        - lab_domain
        - architecture_domains
        - stack_layers
        - lifecycle_phases
        - uses_terms
        - related_practices
        - related_failure_modes
        - related_labs
        - related_chapters
        - implements_practices
        - source_manuscript

    edge:
      required:
        - source
        - relation
        - target
    """)


def project_start_checklist() -> str:
    return textwrap.dedent("""\
    # Project Start Checklist

    ## Repository bootstrap

    - [ ] Repository structure created
    - [ ] `README.md` reviewed
    - [ ] `docs/` reviewed
    - [ ] `reports/phase-validation/` present
    - [ ] `context/templates/` reviewed
    - [ ] `practices/README.md` reviewed
    - [ ] `labs/README.md` reviewed

    ## Branches

    - [ ] `editorial-dev` created
    - [ ] `phase/migration` created
    - [ ] `phase/alignment` created
    - [ ] `phase/stabilization` created
    - [ ] `phase/enrichment` created
    - [ ] `phase/labs` created
    - [ ] `phase/editorial-graph` created

    ## Initial documentation

    - [ ] `docs/GIT-WORKFLOW.md` reviewed
    - [ ] `docs/BRANCH-PLAN.md` reviewed
    - [ ] `docs/WORKING-MODE.md` reviewed

    ## Editorial graph readiness

    - [ ] `editorial/terminology.md` exists
    - [ ] `editorial/system-model.yaml` exists
    - [ ] `editorial/graph-config.yaml` exists
    - [ ] `editorial-graph/schema/graph-schema.yaml` exists
    - [ ] `editorial/knowledge-map.md` exists
    """)


def branch_plan() -> str:
    lines = [
        "# Branch Plan",
        "",
        "## Permanent branches",
        "",
        "- `main`",
        "- `editorial-dev`",
        "",
        "## Phase branches",
        ""
    ]
    for branch in PHASE_BRANCHES:
        lines.append(f"- `{branch}`")
    lines.extend([
        "",
        "## Recommended workflow",
        "",
        "1. Create `editorial-dev` from the repository root state.",
        "2. Create one `phase/*` branch from `editorial-dev`.",
        "3. Complete the scope of the phase.",
        "4. Validate the phase using `reports/phase-validation/*.md`.",
        "5. Merge back into `editorial-dev`.",
        "6. Publish from `editorial-dev` when appropriate.",
        ""
    ])
    return "\n".join(lines)


def git_workflow() -> str:
    return textwrap.dedent("""\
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
    """)


def branch_commands_script() -> str:
    commands = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        "",
        "git checkout -b editorial-dev || git checkout editorial-dev",
        ""
    ]
    for branch in PHASE_BRANCHES:
        commands.extend([
            "git checkout editorial-dev",
            f"git checkout -b {branch} || git checkout {branch}",
            ""
        ])
    return "\n".join(commands)


def practices_readme() -> str:
    return textwrap.dedent("""\
    # Practices

    This directory contains reusable practical artifacts that complement the handbook.

    ## Subdirectories

    - `decision-guides/`
    - `engineering-patterns/`
    - `failure-modes/`
    - `playbooks/`
    - `checklists/`

    Prefer linking to a practice artifact rather than duplicating practical guidance across chapters.
    """)


def labs_readme() -> str:
    return textwrap.dedent("""\
    # Labs

    This directory contains hands-on labs related to handbook chapters and practices.

    ## Recommended relationship

    ```text
    chapter → practice → lab
    ```

    Each lab should include clear objectives, implementation steps, and reproducibility instructions.
    """)


def chapter_frontmatter_template() -> str:
    return textwrap.dedent("""\
    ---
    id: example-chapter-id
    type: chapter
    title: Example Chapter Title
    section: example-section
    part: 01-example-part
    status: draft

    architecture_domains: []
    stack_layers: []
    lifecycle_phases: []

    uses_terms: []
    related_practices: []
    related_failure_modes: []
    related_labs: []

    source_manuscript: []
    ---

    # Example Chapter Title

    Add chapter content here.
    """)


def practice_frontmatter_template() -> str:
    return textwrap.dedent("""\
    ---
    id: example-practice-id
    type: engineering-pattern
    title: Example Practice Title
    status: draft

    practice_category: engineering-pattern

    related_chapters: []
    related_terms: []
    related_failure_modes: []
    related_labs: []
    ---

    # Example Practice Title

    ## Problem

    Describe the problem.

    ## Solution

    Describe the solution.
    """)


def lab_frontmatter_template() -> str:
    return textwrap.dedent("""\
    ---
    id: example-lab-id
    type: lab
    title: Example Lab Title
    status: draft

    lab_domain: retrieval-systems

    related_chapters: []
    implements_practices: []
    uses_terms: []
    ---

    # Example Lab Title

    ## Objectives

    Add objectives here.

    ## Steps

    Add lab steps here.
    """)


def section_index_frontmatter_template() -> str:
    return textwrap.dedent("""\
    ---
    id: example-section-index
    type: section-index
    title: Example Section
    section: example-section
    part: 01-example-part
    status: active
    related_chapters: []
    ---

    # Example Section

    ## Context

    Add section context here.
    """)


def editorial_knowledge_map() -> str:
    return textwrap.dedent("""\
    # Editorial Knowledge Map

    ## Foundations
    - ai-systems-engineering
    - model-behaviour
    - prompts
    - context windows

    ## System Architecture
    - prompt systems
    - retrieval systems
    - tool systems
    - workflow systems
    - agent systems

    ## Retrieval Systems
    - chunking
    - embeddings
    - vector databases
    - reranking
    - context construction

    ## Evaluation and SDLC
    - evaluation pipelines
    - regression testing
    - release management

    ## Platform and Infrastructure
    - model routing
    - semantic caching
    - gateways
    - serving

    ## Operations, Security and Governance
    - observability
    - incident response
    - prompt injection
    - guardrails
    """)


def create_phase_validation_stub(name: str) -> str:
    title = name.replace(".md", "").replace("-", " ").title()
    return f"# {title} Validation\n\n## Status\n\n- [ ] In progress\n- [ ] Ready for merge\n- [ ] Blocked\n"


def main() -> None:
    args = parse_args()
    root = Path(args.root).resolve()

    for d in ["manuscript", "handbook", "context", "workflows", "tooling", "reports", "docs"]:
        ensure_dir(root / d)

    if args.with_practices:
        ensure_dir(root / "practices")
        for d in ["decision-guides", "engineering-patterns", "failure-modes", "playbooks", "checklists"]:
            ensure_dir(root / "practices" / d)
        write_file(root / "practices" / "README.md", practices_readme(), args.overwrite)

    if args.with_labs:
        ensure_dir(root / "labs")
        for d in ["foundations", "system-architecture", "retrieval-systems", "evaluation", "platform", "operations"]:
            ensure_dir(root / "labs" / d)
        write_file(root / "labs" / "README.md", labs_readme(), args.overwrite)

    if args.with_editorial_graph:
        ensure_dir(root / "editorial")
        ensure_dir(root / "editorial-graph" / "schema")
        ensure_dir(root / "editorial-graph" / "generated")

    ensure_dir(root / "handbook" / "assets" / "diagrams")
    ensure_dir(root / "handbook" / "parts")
    write_file(root / "README.md", root_readme(), args.overwrite)
    write_file(root / ".gitignore", gitignore(), args.overwrite)
    write_file(root / "handbook" / "index.md", handbook_index(), args.overwrite)

    for slug, title in PARTS:
        ensure_dir(root / "handbook" / "parts" / slug / "chapters")
        section_slug = slug.split("-", 1)[1]
        write_file(root / "handbook" / "parts" / slug / "index.md", section_index_frontmatter(section_slug, slug, title), args.overwrite)

    for d in ["core", "sections", "chapters", "templates"]:
        ensure_dir(root / "context" / d)

    for name in ["HANDBOOK-BRIEF.md", "HANDBOOK-MODEL.md", "STYLE-GUIDE.md", "STRUCTURE-MAP.md", "TERMINOLOGY.md"]:
        write_file(root / "context" / "core" / name, f"# {name.replace('.md','')}\n", args.overwrite)

    for name in SECTION_CONTEXTS:
        write_file(root / "context" / "sections" / name, f"# {name.replace('.ctx.md','').replace('-',' ').title()}\n", args.overwrite)

    write_file(root / "context" / "templates" / "chapter-template.md", chapter_frontmatter_template(), args.overwrite)
    write_file(root / "context" / "templates" / "practice-template.md", practice_frontmatter_template(), args.overwrite)
    write_file(root / "context" / "templates" / "lab-template.md", lab_frontmatter_template(), args.overwrite)
    write_file(root / "context" / "templates" / "section-index-template.md", section_index_frontmatter_template(), args.overwrite)
    for name in ["placeholder-template.md", "engineering-pattern.md", "decision-framework.md", "failure-mode.md", "playbook.md"]:
        write_file(root / "context" / "templates" / name, f"# {name.replace('.md','').replace('-',' ').title()}\n", args.overwrite)

    for d in ["alignment", "editorial", "writing"]:
        ensure_dir(root / "workflows" / d)

    for name in ["alignment-decision-guide.md", "align-1-to-1.md", "align-many-to-1.md", "align-index.md"]:
        write_file(root / "workflows" / "alignment" / name, workflow_stub(name.replace(".md", "").replace("-", " ").title()), args.overwrite)

    for name in ["edit-existing-chapter.md", "cross-chapter-consistency.md", "structural-review.md", "consolidate-imported-chapters.md", "enrich-chapter-with-practices.md", "write-practice-artifact.md"]:
        write_file(root / "workflows" / "editorial" / name, workflow_stub(name.replace(".md", "").replace("-", " ").title()), args.overwrite)

    for name in ["write-new-chapter.md", "write-section-index.md", "write-lab.md"]:
        write_file(root / "workflows" / "writing" / name, workflow_stub(name.replace(".md", "").replace("-", " ").title()), args.overwrite)

    ensure_dir(root / "reports" / "phase-validation")
    for name in PHASE_VALIDATION_FILES:
        write_file(root / "reports" / "phase-validation" / name, create_phase_validation_stub(name), args.overwrite)

    for name in ["WORKING-MODE.md", "PUBLISHING.md", "PRACTICAL-ENRICHMENT-PLAN.md", "HANDS-ON-LABS-PLAN.md"]:
        write_file(root / "docs" / name, f"# {name.replace('.md','').replace('-',' ').title()}\n", args.overwrite)

    if args.with_branch_docs:
        write_file(root / "docs" / "BRANCH-PLAN.md", branch_plan(), args.overwrite)
        write_file(root / "docs" / "GIT-WORKFLOW.md", git_workflow(), args.overwrite)
        write_file(root / "tooling" / "create_phase_branches.sh", branch_commands_script(), args.overwrite)

    if args.with_project_checklist:
        write_file(root / "docs" / "PROJECT-START-CHECKLIST.md", project_start_checklist(), args.overwrite)

    if args.with_editorial_graph:
        write_file(root / "editorial" / "terminology.md", editorial_term_file(), args.overwrite)
        write_file(root / "editorial" / "system-model.yaml", editorial_system_model(), args.overwrite)
        write_file(root / "editorial" / "graph-config.yaml", editorial_graph_config(), args.overwrite)
        write_file(root / "editorial-graph" / "schema" / "graph-schema.yaml", graph_schema(), args.overwrite)
        if args.with_editorial_map:
            write_file(root / "editorial" / "knowledge-map.md", editorial_knowledge_map(), args.overwrite)

    print(f"Bootstrapped repository at: {root}")


if __name__ == "__main__":
    main()
