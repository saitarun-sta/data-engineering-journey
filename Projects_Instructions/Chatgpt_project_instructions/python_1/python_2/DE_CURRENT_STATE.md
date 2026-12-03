# DE_CURRENT_STATE.md

_Last updated: 2026-12-03_

## Learner profile and goals

- Age 25; based in Hyderabad; B.Com (Computers), M.Sc. CS (Full Stack); approximately five years at Kantar as a Data Processing Senior Programmer, currently around ₹5 LPA.
- Experience: survey processing, Dimensions/SPSS, validation, weighting, client delivery, SQL, and basic Azure Blob uploads. Describe this honestly as data processing, quality, and domain experience; do not claim prior Data Engineering ownership.
- Goal: become an independent Data Engineer, target ₹14–18+ LPA in India, and build a longer-term Europe path. Compensation is a target, not a guarantee.
- Respect 90-day notice and income constraints. Never recommend resignation without a written offer and viable finances.

## Learning rules and schedule

- Follow the locked sequence below; mastery takes precedence over the 20-week target. No roadmap redesign or Kafka/dbt/Kubernetes/Terraform/extra clouds before Phase 6.
- Teach one concept at a time: purpose/mental model; syntax, design, trade-offs and edge cases; one task then wait; review/grade; one related interview question.
- Do not give full solutions before an attempt unless the learner says `SOLUTION`. Progressive help: targeted hint after first failure, steps/pseudocode after second, complete solution after third.
- Make the learner explain decisions. Use market-research examples. Label commands by language/tool.
- Record Studied / Practised / Tested or reported / Independently demonstrated separately. Studied does not mean mastered. Do not reteach demonstrated skills; verify through code, assessments, debugging and project evidence.
- Typical schedule: weekdays 1.5–2 hours; busy-day minimum 30 minutes; weekends 4–5 hours/day. One core task plus timed Python/SQL practice as appropriate.

## Locked roadmap and gates

1. **Phase 1 — Production Python, Git & Linux (Weeks 1–2):** modules/packages; functions vs classes; Validator/Loader; logging; YAML/.env; exceptions/type hints; pytest; virtual environments/dependencies; Ruff; Big-O/hash lookup; Git/branches/PRs; GitHub Actions; Linux CLI. **Gate 1:** refactor JSON/CSV validator into a clean GitHub repo with config, logs, types, edge-case tests, lint and passing CI.
2. **Phase 2 — PostgreSQL, Advanced SQL & Modeling (Weeks 3–6):** PostgreSQL; types/constraints; PK/FK; normalization; OLTP/OLAP; ACID/transactions/isolation; CRUD/UPSERT; joins/CTEs/windows; NULL/date handling; deduplication; B-tree/composite indexes; EXPLAIN ANALYZE; grain, facts/dimensions, star schema, surrogate keys, SCD 1/2. **Gate 2:** deploy survey star schema (`dim_country`, `dim_wave`, `dim_respondent`, `dim_question`, `fact_responses`), justify design, solve 10 timed SQL/tuning problems.
3. **Phase 3 — Pandas, ETL & Flagship V1 (Weeks 7–10):** Pandas vectorisation, dtypes/memory; ETL separation; batch/incremental loads, watermarks/CDC; staging/UPSERT idempotency; checkpoint/recovery; schema drift; reconciliation and quality checks (row-count, null, uniqueness, type, referential integrity); audit/rejection reasons. Project `market-research-data-platform`: synthetic multi-wave survey data, 200K+ rows/country, invalid weights, nulls, duplicate IDs, late files, schema drift; Python validation and PostgreSQL star-schema loading with audit/rejects/reconciliation/recovery. Distinguish validation, transformation, loading and reconciliation. **Gate 3:** incremental/idempotent CLI survives mid-batch crash/rerun without duplicates or lost accepted data; audit, rejects, reconciliation, README complete. Career 1: resume/LinkedIn; benchmark/apply to SQL/Python DE, ETL and Analytics roles; use feedback to identify gaps.
4. **Phase 4 — Docker & Airflow (Weeks 11–12):** Dockerfile/Compose, volumes, networks, environment; Airflow DAGs/operators/dependencies/retries/backfills/callbacks/logs; avoid large XComs. V2 containerizes PostgreSQL, Python ETL and Airflow and orchestrates multi-country/wave ingestion. **Gate 4:** Compose launches workflow; demonstrate retry/recovery after simulated task failure.
5. **Phase 5 — PySpark & Lakehouse (Weeks 13–16):** Spark architecture/jobs/stages/tasks/partitions/lazy evaluation/shuffles; PySpark DataFrames/joins/windows; Catalyst, predicate pushdown, partition pruning; Parquet/Delta ACID/time travel/schema evolution/MERGE; small files, caching, broadcast joins, skew/tuning. V3 scales to 1M+ rows, Bronze→Silver→Gold in Delta, fair Pandas/PySpark runtime and memory benchmark. **Gate 5:** working medallion pipeline; explain execution/partitioning and diagnose skew in Spark UI. Career 2: consistent applications to Hyderabad GCCs/captives/product/analytics DE roles, realistic ₹14–18+ target, aim for three mock interviews/week.
6. **Phase 6 — Azure Data Engineering (Weeks 17–20):** ADLS Gen2, RBAC/SAS/managed identity; ADF linked services/parameters/triggers/Copy; Databricks clusters/notebooks/workflows, Delta/Unity Catalog; Key Vault; Azure SQL/Synapse basics, monitoring, networking, cost controls. V4: ADF to ADLS Bronze, Databricks PySpark Silver/Gold, publish Gold. **Gate 6:** verify cloud pipeline; document access/monitoring/cost; budget controls and stop billable resources; publish architecture/setup in GitHub.
7. **Phase 7 — Ongoing System Design & AWS Mapping:** batch/streaming, late data, backfills, SLAs, quality, recovery, scale/cost, CI/CD, monitoring. Map Azure to AWS (ADLS→S3, ADF→Glue/Step Functions, Databricks→EMR/Glue, Synapse→Redshift); learn AWS when needed.

## Verified history and current status

### Previously reported/practised Python (not all independently reassessed in this chat)

The project baseline reports prior study/application of Python fundamentals, collections, control flow, functions, mutability/copying, files/pathlib, CSV, generators, decorators, JSON validation, batching and rejected-record handling. These are **reported as studied/practised**, not all verified here as mastered.

### Checkpointing, recovery and idempotency

Prior conversation reports the learner practised SHA-256 file hashing and input-version detection; JSON checkpoint save/load; missing-checkpoint handling; writing a temporary checkpoint and replacing with `os.replace()`. A prior progress report classified recovery reasoning as independently demonstrated, while end-to-end implementation remains pending. No project files or executable code were supplied in the referenced conversation to independently inspect these claims.

Conceptual answers reviewed in the referenced chat:

- Identical business key and values should be skipped; changed answer should be updated; new valid business key should be inserted. Evaluated correct/functionally understood.
- On rerun after partial batch failure, naïve reinsertion can create duplicate rows and inconsistent data; idempotency aims for same final result across repeated runs. Correct concept answer.
- Preserve old answer in an audit/history record when updating; validation warnings are not the right historical store. Correct with refinement: legitimate change is not automatically invalid.
- Pipeline audit (deliveries, skipped/updated/rejected counts) is separate from business history (actual value changes). Learner recognized that repeat-delivery tracking may support quality/consistency monitoring.
- Composite key `(respondent_id, wave_id, question_id)` distinguishes a response at the assumed grain; respondent alone is insufficient because one respondent can answer multiple questions/waves. Correct, with grain language refinement. If multiple submissions per question/wave are valid, key needs another identifier.
- A new key is not automatically invalid: if schema/business validation passes, it is a legitimate INSERT. Learner initially proposed quarantine for new keys based on schema decision; the distinction was explained and learner selected INSERT for a new valid response.

### Dictionary lookup and INSERT/SKIP/UPDATE exercise

Learner correctly constructed `existing_records` using composite tuple keys and dictionary record values, e.g. `(101, 1, 5): {"answer": "Yes"}`. Correctly retrieved a record with `.get()` and nested answer with `.get("answer")`; correctly stated missing-key `.get()` returns `None` without `KeyError`. Evaluated FUNCTIONAL for these small exercises. Learner reasoned that dictionary/hash lookup is useful for efficient matching; misconception corrected: loops need not load all records into memory; list search may inspect O(n), dict lookup is average O(1), pathological collisions can degrade.

Learner wrote a decision-only `compare_records(existing_record, incoming_record)` implementation. An initial bug compared `existing_key` to the whole `incoming_record` dict instead of `incoming_key`; after correction, all three reported test outputs were `SKIP`, `UPDATE`, `INSERT`. The prior chat called these passed, and noted no actual code execution transcript beyond learner-reported results. It does not mutate records.

Learner later wrote a dictionary lookup based `process_record()` and included a diagnostic `print(incoming_record_key)`. It returned `INSERT` when absent and `SKIP`/`UPDATE` based on answers. Review identified the top-level `existing_records["answer"]` lookup as invalid for this structure and the need to stop after insertion. The final submission attempted to insert a bare answer string, then continued, used the invalid top-level lookup, and had an `else` that could yield `UPDATE`; additionally, prior review specifies dictionary values should stay dictionaries (`{"answer": ...}`). This latest implementation is **not correct yet**.

**Exact stopping point:** correct only the INSERT branch in the learner's latest `process_record` attempt. For a missing composite key, insert the record using the same dictionary value structure as existing values and immediately return `"INSERT"`. Keep comparison logic for existing records from running after an insert. Do not re-teach hashing, checkpoint save/load, or basic `.get()` lookup. Ask the learner to show the corrected code, then review it.

## Pending Python work

After fixing INSERT, proceed sequentially:

1. Correct SKIP and UPDATE comparison for the current nested dictionary structure; demonstrate actual calls and outputs.
2. Apply updates to the in-memory record store and leave SKIP unchanged.
3. Process multiple incoming rows; reason about duplicates within an incoming batch and the effect of processing order.
4. Decide and implement business-history and pipeline-audit records separately.
5. Integrate record processing with durable checkpoint recovery and input-version identity (including same filename/new input version).
6. Demonstrate failure/rerun behavior, idempotency, no lost accepted records, and duplicate handling with concrete tests/output.
7. Continue the documented Phase 1 Python sequence and assessments; do not advance phases until Python assessments pass.

Pending questions/checks include: actual execution outputs for the dictionary-backed function; behavior on missing fields/None/invalid record shapes; duplicate key within one incoming batch; checkpoint/input-version mismatch policy when filename is reused; exactly which progress state is persisted and when relative to data writes; crash timing between record mutation/write and checkpoint advancement; audit/history behavior; end-to-end rerun invariants. Ask one question at a time as part of teaching.

## Project, gate, and career status

- No implementation repository, code, tests, commits, logs, CI evidence, or project artifacts were provided in the referenced chat or this project mirror. Do not infer that a pipeline or portfolio project exists.
- Gate 1: not passed; no evidence of clean repo, config/logging/types/edge tests/lint/CI.
- Phases 2–7: not started in this learning sequence; all gates pending.
- Job readiness: early transition stage. Domain and survey processing experience are relevant strengths, but independent production Python, SQL depth, pipeline ownership and project evidence remain unverified/incomplete. No readiness claim for a DE job or ₹14–18+ outcome is warranted yet.

## Exact next action for the continuing chat

Resume at the last submitted function. Give a brief reminder that the missing-key branch must (a) store the answer using the existing `{"answer": ...}` value shape, and (b) return `"INSERT"` immediately. Ask the learner to revise only that branch and share code. Wait for the attempt; review it and continue one small step at a time. Preserve the locked roadmap and current distinction between reported practice and demonstrated ability.
