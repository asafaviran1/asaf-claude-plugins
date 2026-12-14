---
name: data-definitions
description: "Documents what data means and defines metrics once. Catalog mode writes data-definitions entries for tables and columns (grain, business meaning, units, quality, lineage, governance) and source-to-target schema mappings for ETL or dbt. Semantic mode codifies metrics, dimensions, and entities as validated YAML following dbt Semantic Layer / MetricFlow conventions (also Cube or LookML), so every analyst, dashboard, and AI prompt uses the same definition. Use for \"what does this column mean?\", \"how is this metric calculated?\", building a data dictionary or catalog entry, mapping or comparing schemas, tracing column lineage, or settling a disputed KPI definition. Not for computing standard SaaS or e-commerce metrics (business-metrics) or for a project-wide AI context file (data-context)."
---

# Data Definitions

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Two jobs that feed each other: say what the data means (catalog), then define each metric once, in code (semantic layer).

## When to use
- A table needs to be discoverable; analysts keep asking what a column means
- Integrating a source, designing an ETL/dbt model, or auditing a migration
- Teams use different SQL for the same KPI, or no canonical definition exists
- Setting up a semantic layer, or giving AI tools governed definitions

## Process

**Catalog mode** (tables and columns)
1. **Extract technical metadata**: `scripts/catalog_extractor.py --conn <connection-string> --table orders --output orders.md` (or query `INFORMATION_SCHEMA`).
2. **Confirm grain and purpose with the data owner**: what one row is, owning team, criticality, main uses. Don't guess.
3. **Describe columns**: one plain sentence each, example values, units, time zone, valid values, what NULL means (`references/catalog_standards.md`).
4. **Quality and lineage**: completeness, freshness, duplicates, known issues; upstream sources and downstream consumers.
5. **Map schemas when integrating**: `scripts/schema_compare.py --source src.csv --target tgt.csv --output mapping.md`. Write each derived mapping as exact SQL (`amount_cents / 100.0`) and decide on every unmapped column (`references/schema_mapping_patterns.md`).
6. **Govern and publish**: access level, sensitivity tags, retention; fill `assets/catalog_entry_template.md` and/or `assets/schema_mapping_template.md`.

**Semantic mode** (metrics, dimensions, entities)
7. **Collect the definition**: formula, grain, source table, time column and time zone, inclusions and exclusions (test accounts, refunds, statuses), owner, good-value range. Resolve disagreements with the owner now (`references/metric_definition_framework.md`, `references/dimension_hierarchy_patterns.md`).
8. **Scaffold**: `scripts/metric_template_generator.py --type metric --name net_revenue --output net_revenue.yaml` (also `--type dimension`, `--type entity`).
9. **Validate**: `scripts/model_yaml_validator.py --input net_revenue.yaml --strict` checks required fields, metric types, dimension references, leftover placeholders. Align field names with `references/dbt_semantic_layer_guide.md`; reference shapes in `assets/metric_definition.yaml`, `assets/dimension_definition.yaml`, `assets/entity_definition.yaml`.
10. **Publish**: commit the YAML, add the plain-language definition to the catalog, and link it from DATA_CONTEXT.md (`data-context`).

Repo procedures: `references/catalog-procedure.md`, `references/semantic-model-procedure.md`.

## Inputs the skill needs
- Required: table(s), schema export, or the metric and its calculation logic
- Required: a data owner or SME to confirm meaning
- Optional: target schema, transformation code, target semantic framework, governance policies

## Output
- Catalog entry (technical, business, quality, lineage, governance) and/or schema mapping
- Validated metric, dimension, and entity YAML with a plain-language definition

## Common traps
- Descriptions that restate the column name ("customer_id: the customer ID")
- No grain documented, the root of most bad joins
- Silent unit or time-zone assumptions (cents vs. dollars, UTC vs. local)
- Ratio metrics defined as averages of row-level ratios instead of sum/sum
- Several "official" definitions and no owner to break ties

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: define "active customer" and "net revenue" for a subscription app (grain, time column, exclusions) and fill a metric YAML stub.
