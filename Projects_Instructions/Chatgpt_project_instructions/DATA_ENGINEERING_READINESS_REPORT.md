# Data Engineering Readiness Report

**Assessment date:** 22 November 2026  
**Purpose:** Evidence-based baseline, not a claim of job readiness based on lesson completion.

## Overall verdict

You have relevant domain and delivery experience from roughly five years at Kantar in data processing, validation, market research workflows, SQL, SPSS and Dimensions. That experience is valuable for a Data Engineering transition, but it should be described as data processing experience, not five years of Data Engineering. Your Azure Blob exposure is delivery exposure unless you can substantiate broader engineering responsibilities.

The available hands-on Python evidence is strongest in record validation, JSON schema handling, batch creation and dataset-level aggregation. You have also done meaningful CSV reading/writing work and pathlib exercises. Your saved JSON scripts show real implementation and debugging, while also showing that this is still an exercise-level pipeline: the integrated functions are grouped in a single script rather than a tested package, the batch creator materializes all batches in memory, and there is no automated test suite or durable output/checkpoint mechanism.

**Readiness today:** credible candidate for selective transition, junior/associate, ETL, data quality, or data-processing roles where your domain experience counts. The evidence does not yet support presenting yourself as an independently operating mid-level Data Engineer. SQL may be stronger than this export can prove; it is **not verified here**, not assumed absent.

The ₹14–18+ LPA ambition is a stretch target, not a defensible guaranteed outcome today. It becomes more plausible when you can demonstrate independent Python and SQL, a complete portfolio pipeline, and one cloud stack. Current salary estimates are inconsistent: Flexiple reports a Hyderabad Data Engineer median of ₹9.7L, while JobSpri’s smaller experience-banded estimate reports a ₹18.2L median for 2–5 years. These are market indicators, not an individual forecast. Michael Page says its salary benchmark tool uses placements and advertised roles from the prior 12 months, but compensation still varies by employer, interview performance, fixed/variable split and how your prior experience is credited. ([Flexiple Hyderabad estimate](https://flexiple.com/salary/data-engineer/hyderabad), [JobSpri Hyderabad estimate](https://www.jobspri.com/salary-guide/data-engineer-salary-in-hyderabad), [Michael Page benchmark methodology](https://www.michaelpage.co.in/salary-benchmark-tool))

## Evidence inspected and limits

Inspected:

- The supplied chronological ChatGPT export ZIP, including the `Python` conversation and its actual user messages/submissions.
- `DE_CURRENT_STATE.md` from `C:\Users\saita\OneDrive\Desktop\LearningHub\Projects\Project_status`.
- The two saved exercise files in `C:\Users\saita\OneDrive\Desktop\LearningHub\Python\Python\Python\Python Concepts\python_with_JSON`:
  - `process_record_exercise1.py`
  - `batch_process_exercise2.py`
- The project instructions in this project context and the workspace contents. The project’s `sources/` directory is empty. No SQL, Git, Linux, database, cloud pipeline, portfolio repository, CI/CD, or project test files were present in the inspected workspace.
- Current public role descriptions and salary indicators, checked on 22 November 2026.

The export has one conversation titled `Python`; no separate SQL, interview, Azure, or project-construction conversation was found in it. Conversation history shows learning attempts, but not whether you can reproduce them independently today. The two saved scripts are evidence of actual code, not a complete project or production deployment. SQL experience, Azure Blob work, notice period, compensation and education come from your supplied background; they were not independently verified against employment records.

## Mastery scale

- **NOT STARTED:** explicit evidence that work has not begun.
- **INTRODUCED:** learned through explanation or demonstration.
- **PRACTISED:** attempted one or more exercises.
- **APPLIED:** used in a practical task or integrated exercise.
- **REVIEWED:** reassessed after initial learning.
- **STRONG:** repeatedly demonstrated independent problem-solving.
- **NOT VERIFIED:** insufficient accessible evidence to place the skill more precisely.

Levels below describe historical evidence. They do not certify current interview performance. “Applied” is not “Strong.”

## Complete skill matrix

| Skill/topic | Historical level | Evidence | Current limitation / next improvement |
|---|---|---|---|
| Core Python, types, conversion, operators, strings | PRACTISED | Earlier exercises and later applied code use types, conversions, comparisons and string normalization. | No fresh independent assessment; revisit only through integrated debugging, not a restart. |
| Collections, indexing, mutability, copying | PRACTISED | Work with lists/dicts/sets in validators, batches, warning/error collections and row copies; user corrected shallow row-copy handling in CSV rejection output. | Nested mutable data and copy depth need targeted review if they arise in real code. |
| Conditions, loops, comprehensions | PRACTISED | Used repeatedly in validation and batch loops; also answered control-flow and iterator questions. | No timed problem-solving sample; current fluency unverified. |
| Functions, parameters, return values, scope, `*args`/`**kwargs` | APPLIED for ordinary functions; NOT VERIFIED for advanced arguments/scope | Independent validator, record, batch and dataset functions were submitted. | No module/package boundaries or broad design assessment. |
| `pathlib` and paths | PRACTISED; user reports complete | Aug 30 path properties and construction were attempted; the export also records the later correction that pathlib was completed. | Do not repeat the lesson. Reassess only if a concrete filesystem bug appears. |
| Text and JSON file I/O | NOT VERIFIED | JSON strings were parsed with `json.loads`; saved scripts exist. This is not evidence of durable JSON file reading/writing. | Practise file-based input/output within the integrated pipeline when appropriate. |
| CSV reader / `DictReader` | PRACTISED | Aug 31 attempt correctly noted CSV values arrive as strings and converted `row["age"]` before numeric comparison. | Robust malformed-row and missing-header handling was not independently established as strong. |
| CSV writer / `DictWriter` | APPLIED | Sep 2 `writer`/`writerows`, `newline=""`, `DictWriter`, `writeheader`; Sep 17 valid/rejected record export. | Early typo (`DictWrite`) and row-shape/copy mistakes were corrected. Do not restart CSV; verify only through a targeted integrated task if needed. |
| Validation, normalization, schema evolution, data quality | APPLIED | JSON record processor handles schema versions, required/unexpected fields, type/range checks, normalization, warnings and accumulated errors. | Duplicate JSON keys were observed to be accepted with the last value retained; strict duplicate-key handling was discussed but not completed. No external data-quality framework. |
| JSON parsing and exception handling | APPLIED in record parsing; broader exception handling PRACTISED | User code catches `JSONDecodeError` and `TypeError`, returns structured results and continues across records. | Not a complete treatment of exception propagation, custom exceptions, cleanup, or failure policy. Avoid broad catches that hide failures. |
| Batch creation and input validation | APPLIED | `create_batches()` validates list and batch size, handles empty list, and returns batches; user handled zero/negative/type edge cases. | The function builds and retains a list of all batches; this is not streaming. |
| Batch processing and dataset orchestration | APPLIED | Integrated six-record challenge produced 3 valid / 3 invalid across 3 batches; bad records did not stop the remaining processing. | The current pipeline is in-memory and not durable. Isolated record failures are handled; unexpected processing errors and partial output commits are not fully designed. |
| Iterators and generators | PRACTISED | Oct 2–6 predictions/explanations covered lazy consumption, `yield`, generator expressions and memory. | A generator’s position survives only while that generator/process is alive; it does not resume after a crash. That boundary needs checking alongside checkpoints. |
| Decorators and `functools.wraps` | PRACTISED / small APPLIED exercise | User traced decorator call/wrapper behavior and submitted a `log_execution` decorator with `@wraps`, exception re-raise and `finally`. | Small exercise evidence only; no reusable package or test evidence. |
| Context managers | PRACTISED for built-in `with open(...)` | CSV code used `with open(..., newline="")`. | Custom context managers and resource-lifecycle design are NOT VERIFIED. |
| Modules, packages, virtual environments, dependencies | NOT VERIFIED beyond standard-library imports | `import csv` and `import json` appear in submitted scripts. | No evidence of user-created modules/packages, environment setup, dependency pinning, or clean project layout. |
| OOP | NOT VERIFIED | No user-authored class/object exercise found. Mentions of `int` as a class/subclass do not demonstrate OOP. | Assess only when needed in the fixed Python sequence; do not infer ability either way. |
| Type hints | NOT VERIFIED | No annotation-based implementation found. | Learn practical annotations while improving project code. |
| Automated tests / pytest | NOT VERIFIED | User asked for test cases to paste/run and executed examples; no pytest files or assertions were found. | Distinguish manual example runs from repeatable automated tests. |
| Logging | NOT VERIFIED | No logging configuration or structured log evidence. | Add operational logs to a complete pipeline after core behavior is tested. |
| Debugging and correction | PRACTISED / APPLIED | Corrected errors around boolean-as-integer validation, result structure, CSV rejection-row copying, and code contracts; submitted traceback and revised code. | Need independent diagnosis of unfamiliar code and tests that catch regressions. |
| Problem-solving and explanation | PRACTISED | Correctly reasoned about several loops, generators, type conversion and batch design decisions. | Most evidence is within a coached sequence; no blind coding or interview simulation has validated transfer. |
| Git/GitHub | NOT VERIFIED | No commands, repository, commits, branches, PRs or GitHub artifacts inspected. | Complete the fixed Git/GitHub stage and publish project work with a clear history. |
| Linux / CLI | NOT VERIFIED | No terminal or shell exercises found. | Complete the fixed Linux/CLI stage; demonstrate navigation, pipes, permissions and process basics. |
| SQL querying | NOT VERIFIED in this evidence set; work exposure self-reported | Background states about five years using SQL in data processing. The export contains no representative submitted SQL queries to review. | Must assess query writing directly: joins, aggregation, NULLs, CTEs, windows, deduplication and correctness. Do not discount the work history, but do not infer interview readiness. |
| PostgreSQL | NOT VERIFIED | No database connection, DDL/DML, transaction, index or PostgreSQL artifact inspected. | Build and explain a relational model and load/query it. |
| Advanced SQL and optimisation | NOT VERIFIED | No window-function, execution-plan, index or optimisation attempt found. | Validate through focused query exercises after fundamentals. |
| Data modelling / dimensional modelling | NOT VERIFIED | Market research domain context exists, but no schema, grain statement, fact/dimension design, keys, or SCD implementation was found. | Design the synthetic respondent/wave/answer model in the fixed sequence. |
| Pandas | NOT VERIFIED | No DataFrame code or notebook found. | Learn after SQL/modeling per the fixed roadmap. |
| ETL/ELT and pipeline concepts | INTRODUCED; small in-memory pipeline APPLIED | Record validation → batch creation → batch processing → dataset aggregation is implemented. | No source-to-durable-target load, scheduling, schema migration, lineage or deployed pipeline. |
| Incremental processing / idempotency | INTRODUCED; reasoning PRACTISED | User chose bounded incremental batches and explained memory and restart benefits; assistant introduced persistence and idempotency. | No persisted watermark, stable key, upsert, transactional commit, replay or duplicate-prevention code. |
| Checkpoint/recovery | INTRODUCED; needs practice | `DE_CURRENT_STATE.md` identifies this as the exact next task; export shows discussion but no implementation. | Design a durable checkpoint, simulate crash/restart, and reason through output-saved/checkpoint-failed ordering. |
| PySpark / distributed processing / partitioning | NOT VERIFIED | No Spark code or cluster exercise. | Future fixed roadmap stage; do not add optional big-data tools before fundamentals. |
| Airflow / orchestration | NOT VERIFIED | No DAG or scheduler artifact. | Future fixed roadmap stage. |
| Docker | NOT VERIFIED | No image/container work. | Future fixed roadmap stage. |
| Azure Data Engineering | NOT VERIFIED beyond limited Azure Blob delivery exposure | User reports some Blob delivery; no ADF, Databricks, Synapse/Fabric, ADLS pipeline or cloud deployment inspected. | Keep Azure as the primary cloud; convert exposure into demonstrable pipeline work after foundations. |
| AWS equivalents | NOT VERIFIED | No AWS artifacts or evidence. | Learn later, after Azure, per the agreed roadmap. |
| CI/CD | NOT VERIFIED | No pipeline configuration or deployment workflow found. | Later production stage; first use Git and automated tests. |
| Production monitoring, security, scalability, cost | NOT VERIFIED as implementation | Reliability concepts were introduced; exercise pipeline has no monitoring, secrets/access controls, scalable storage, cost controls or production runbooks. | Add these to the flagship platform in the appropriate later stages. |
| Interview coding / SQL / design / behavioural communication | NOT VERIFIED | No full mock interview or independent diagnostic in the inspected sources. Some coached explanations are positive evidence of learning, not interview readiness. | Run one question at a time, beginning with the recovery design task below; later assess coding and SQL separately. |

## Verified practical assessment history

This is a chronological summary of distinct practical checks and exercise-level work, rather than a dump of every conversational “continue” turn. Evaluations below are based on your submitted answers/code and the adjacent review; coached explanations and generated examples are not counted as your work.

| Date / topic | Your attempt or answer | Evaluation and retained lesson |
|---|---|---|
| Aug 29 — loops and control flow | Predicted loop outputs, including that the loop prints `10, 20` before `break` prevents the later print; explained why. | Correct on the break case and several output predictions. These are practice signals, not proof of independent coding fluency. |
| Aug 29–30 — functions, scope, arguments, mutability | Diagnosed a missing `return` as the cause of `None`; answered local versus global scope; corrected a list reassignment/mutation debugging task; answered positional-only and keyword-only parameter scenarios. | Correct after practice, with some initial uncertainty on scope and a correction needed on aliasing/reassignment. Demonstrated understanding of ordinary function flow and call contracts. |
| Aug 30 — comprehensions | Wrote list comprehensions for doubling/filtering, conditional labels, dictionaries and nested combinations; debugged a `0 * number` expression and odd/even predicate. | Practised successfully after targeted corrections. No basis to mark strong. |
| Aug 30 — files and pathlib | Used `with open`, identified that a context-managed file closes at block exit, distinguished overwrite (`w`) from append (`a`), used `\n`, answered `Path` name/suffix/parent and path joining, described `mkdir(parents=True, exist_ok=True)`, `glob` versus `rglob`. | Substantial practical practice; later user correction confirms pathlib is complete. A streaming answer proposed iterating over `file.read_text()`, which still reads the whole file first; memory-safe file iteration remains a specific review point if used in a pipeline. Do not repeat basic pathlib. |
| Aug 31 — CSV reading | Explained that `DictReader` uses the header and produces string values; converted `row["age"]` with `int()` before numeric comparison. | Correct core model and conversion attempt. CSV was already covered; do not restart it. |
| Sep 2 — CSV writing and schema drift | Submitted `csv.writer`/`writerows` with `newline=""`; corrected `DictWrite` to `DictWriter`, added `writeheader()` and `writerows()`, reasoned about fieldnames and extra/missing columns, and chose to detect unexpected schema changes rather than silently ignore them. | Applied CSV write pattern, with a typo corrected. Correctly recognized schema drift as something to track because ignoring it can lose information. |
| Sep 2 — CSV value validation | Built/iterated on `parse_age`: convert with `int`, enforce 0–120, catch `ValueError`/`TypeError`, return `None` for invalid values; predicted valid/invalid outputs. | Applied after guided refinement. Not evidence of a production-grade validation library. |
| Sep 17 — valid and rejected CSV output | Set up separate `DictWriter`s for valid and rejected records. First treated a list of dicts as a dict and then used a list where one row was expected; then copied each rejected row, joined its error list with semicolons, replaced the copied row’s `errors` field and appended it. | Reached a correct row-by-row transformation after two targeted corrections. This is useful evidence of debugging copying, list/dict shapes and CSV serialization. |
| Sep 22 — deduplication and conflicts | Initially deduplicated with a list (`seen`), then distinguished normalized duplicates from business-key conflicts. Wrote code that checked the full key before the business key and added a key before checking it; after feedback, changed the stored state to a dictionary mapping `(name, country)` to prior age and correctly completed the two missing comparison lines. | Final logic correctly classifies new entity as unique, same key/same age as duplicate, and same key/different age as conflict. Earlier attempts show a real weakness in check ordering and choosing `set` versus `dict`; the basic exercise was completed with guidance, not independently first try. |
| Oct 2 — iterators and generators | Predicted generator consumption; initially included values already consumed (`[2, 4, 6]` rather than remaining `[6]`) and mixed up output ordering around `yield`. Correctly wrote filtering generators after correcting the inclusive lower bound from `0 < age` to `0 <= age`; identified that a consumed generator is exhausted and that lazy evaluation limits memory. | Practised and corrected. Important unresolved distinction: generator state is in-process only; it is not a durable restart checkpoint. |
| Oct 6 — decorator mechanics | Explained that the decorator receives the original function and returns a wrapper; initially missed forwarding call arguments; later explained that `functools.wraps` preserves metadata. | Practised. Early confusion on wrapper argument forwarding was corrected; decorator knowledge is not a repeatedly verified production skill. |
| Oct 13 — exceptions, `finally`, decorator debugging | Predicted outputs for success/failure, initially misplaced the order of `finally` versus outer exception handling and was corrected. Correctly identified that returning `None` can suppress a failure, selected re-raising, then submitted a `@wraps` decorator that logs start/failure/end and re-raises. | The final decorator implementation was reviewed as logically correct. The sequence demonstrates learning and debugging, but also records a prior ordering misconception. Avoid claiming mastery of all exception semantics. |
| Oct 17–23 — JSON and record-level fault isolation | Worked through malformed JSON, exception scope and continuing after a bad record; submitted parsing/validation code and later recognized that `return None` can silently hide a parsing failure. | Applied record-level parsing/validation. Error contracts and malformed input handling needed several corrections. |
| Nov 14–15 — batch size and `create_batches()` | Implemented validation for `None`, booleans, non-integers, zero/negative values; tested empty input, smaller-than-batch input, strings and invalid record types; settled on returning `(batches, error)` and checking record type/size. | Applied core batch creation and edge checks after iterative debugging. Recognized that a string is iterable/sliceable but should be rejected by the exercise contract. The function still materializes all batches. |
| Nov 15 — recovery reasoning | Said successful earlier batches should allow resuming at batch 3; identified duplicate records as a consequence if failure handling is wrong; chose incremental processing for memory and tracking benefits. | Correct intuition, but the answer did not specify a durable checkpoint, transaction ordering, stable keys or retry-safe writes. That leaves checkpoint/recovery as the current gap. |
| Nov 17 — final JSON dataset challenge | Submitted output for six mixed V1/V2 records; correctly showed three valid, three invalid, three batches, accumulated field errors, retained rejected records, and a warning for unexpected fields. | Assistant review confirmed all records were accounted for and processing continued through malformed JSON. This is the latest completed substantial exercise. |
| Nov 17 — structured errors and schema behavior | Corrected several parser/result cases over multiple attempts; supplied correct accumulated-error output for blank country, null city and boolean age; supplied correct V1 output with warnings for unexpected `city`/`state`; observed duplicate JSON keys collapse to the last value under `json.loads()`. | Applied schema/error handling. Duplicate-key detection was observed and discussed, but a strict duplicate-key parser was not completed. |

### Assessment questions answered with no verified practical result

- No user-submitted SQL query or SQL interview problem was found in the inspected Python export.
- No Git/GitHub or Linux/CLI exercise was found.
- No OOP, user-created module/package, pytest suite, structured logging, PostgreSQL, Pandas, PySpark, Airflow, Docker, Azure Data Factory/Databricks, or CI/CD implementation was found.
- There was no complete technical mock interview or system-design assessment.

### Questions still pending

1. **Checkpoint/recovery design** — the prompt below has been asked in this conversation, but you have not answered it yet.
2. **SQL diagnostic** — assess current ability directly before assigning a SQL level.
3. **Later practical checks** — test design, integrated Python engineering and interviews as the fixed roadmap reaches them. Do not start several diagnostics at once.

## What you can currently demonstrate from the inspected code

The saved `process_record_exercise1.py` shows that you can write a multi-step JSON record validator using helper functions, dictionaries, lists and sets. It checks schema version, rejects `bool` as an integer, normalizes country/city strings, accumulates multiple field errors, and produces warnings for unexpected keys. It also catches JSON parse/type errors and routes records to valid or invalid results.

The saved `batch_process_exercise2.py` shows batch-size validation, slicing into groups, per-record processing, aggregation, and a consistent dataset-level success/failure result. The export’s final integrated exercise independently records six records, three batches, three valid and three invalid outcomes.

Limits visible in those files:

- Both exercise files are scripts, not a tested package or portfolio repository.
- `process_record_exercise1.py` defines its validator helpers later in the same file, so those functions are available when called after module loading. The implementation is self-contained as a script, but it has not yet been split into a maintainable package with automated tests.
- `create_batches()` materializes every batch into a list before processing. It chunks the list but does not provide streaming input or durable progress.
- There is no persistent output, checkpoint, idempotency key, transaction boundary, test suite, structured logging, config, README or deployment.
- Duplicate JSON object keys are not rejected by ordinary `json.loads()` and remain an uncompleted gap noted in the history.

These are normal next engineering steps for a learning exercise; they are also why the scripts should not be presented as a production platform.

## Job readiness by area

| Area | Assessment today | Reason |
|---|---|---|
| Python | **Early practical foundation; not yet independently job-ready as a DE coding signal** | Applied validators and orchestration exist, but code organization, tests, filesystem pipeline, production error semantics and recovery are incomplete/unverified. |
| SQL | **Unknown from evidence; potentially an existing strength** | Five-year SQL use is reported, but no recent query artifact was available. This is the highest-value item to diagnose before setting a level. |
| Core Data Engineering | **Foundational / transition-stage** | You understand validation, batch boundaries, rejected data and basic resilience concepts; storage, modeling, incremental loads and production operation are unverified. |
| Project / portfolio | **Not yet portfolio-ready** | There are two learning scripts, but no complete repository, README, tests, synthetic end-to-end dataset, database, cloud deployment or evidence of reproducible operation. |
| Technical interviews | **Not verified; likely needs substantial practice** | No timed Python/SQL assessment or mock interview was found. Coached explanations alone cannot establish pass readiness. |
| Overall application readiness | **Selective applications to bridge roles; not broad mid-level DE readiness** | Existing domain/data-processing experience can support transition, but the technical evidence is not yet aligned to independent cloud pipeline ownership. |

Current Hyderabad examples show the gap in role expectations. Crowe’s Junior Data Engineer posting describes 0–2 years relevant experience and asks for basic/intermediate SQL, relational design, ETL/data modeling concepts, basic Azure service awareness, Python/PySpark exposure, and preferred Git/CI/CD familiarity. That is closer to a credible near-term target after targeted SQL verification and project proof. ([Crowe Junior Data Engineer, Hyderabad](https://crowe.wd12.myworkdayjobs.com/en-US/external_careers/job/Hyderabad-Telangana-India/Junior-Data-Engineer_R-51712-1)) Amgen’s Hyderabad Associate Data Engineer description includes Python, PySpark, Databricks, ETL/ELT, data quality and cloud platforms. That is a stretch role until you can demonstrate those tools in a working project. ([Amgen Associate Data Engineer, Hyderabad](https://careers.amgen.com/en/job/hyderabad/associate-data-engineer/87/102473130208)) These postings are examples, not a comprehensive market sample or a claim that a vacancy remains open today.

**Roles to target selectively now:** ETL developer/engineer, data quality or data processing engineer, junior/associate Data Engineer, and transition roles that value market-research/data operations plus SQL. Prioritise roles with mentoring and a clear Python/SQL/cloud pipeline path. Keep the experience description honest: data processing and validation tenure, with limited cloud file-delivery exposure.

**Roles to defer for now:** mid-level roles expecting independent ownership of PySpark/Databricks or ADF pipelines, dimensional warehouse design, production monitoring, on-call recovery, CI/CD and performance/cost tuning. Reassess when you can show those capabilities, not just course completion.

**Compensation:** ₹14–18+ LPA is possible as a target, especially where your prior domain tenure is valued, but it is not supported as a reliable immediate expectation from the current evidence. A move from ₹5 LPA is large; actual offers depend on interview performance, employer segment, role level, fixed versus variable pay and whether the employer credits your five years as relevant. Treat ₹14–18 as an ambitious target to negotiate toward after verifying SQL and building credible evidence—not as a guaranteed floor or reason to resign. Continue protecting current income and plan around the stated ~90-day notice.

## Biggest gaps, ranked

1. **Current SQL proof and PostgreSQL.** This is essential and could materially change the assessment because you report substantial SQL exposure. A direct diagnostic has high value and relatively low improvement cost if your day-to-day SQL remains current.
2. **Complete, reproducible Python engineering.** Turn the exercises into a clean module with tests, config, logging and clear error contracts. This demonstrates independent engineering rather than isolated snippets.
3. **Durable recovery and idempotent loads.** Your pipeline currently has no persisted state or durable sink. This is both the current learning gap and a common production failure mode.
4. **Data modeling and end-to-end loading.** Design a grain and relational/dimensional model, then load synthetic market-research data into PostgreSQL.
5. **Git/GitHub and Linux/CLI.** These are required working habits and currently have no evidence in the inspected sources.
6. **One cloud data stack (Azure).** Blob upload exposure is not equivalent to building an Azure data pipeline. Add ADF/Databricks/ADLS only at the roadmap stage and prove an end-to-end deployment.
7. **Interview fluency.** Practise coding, SQL, debugging, pipeline scenarios and concise explanations under interview conditions.

PySpark, Airflow, Docker, AWS, Kafka, Snowflake, dbt, Kubernetes and Terraform are not current priorities beyond the agreed roadmap. Do not expand the stack before the core evidence is in place.

## Prioritised development plan

This follows the existing fixed roadmap and does not replace it:

1. Complete the exact recovery/checkpoint design task below, then implement and simulate a restart in the JSON pipeline.
2. Finish remaining Python engineering foundations by verifying modules/packages, OOP as needed, tests, logging, configuration and an integrated ETL exercise. Avoid repeating completed pathlib and CSV lessons.
3. Move to Git/GitHub and Linux/CLI, then assess SQL early with independent problems; proceed through PostgreSQL and advanced SQL.
4. Continue into data modeling, Pandas, ETL/ELT, and the synthetic Market Research Data Platform V1. Include tests, logging, quality checks, idempotency and recovery as the codebase evolves.
5. Progress to PySpark, Airflow, Docker and Azure Data Engineering, then production engineering/system design. AWS equivalents come later.
6. Begin selective applications before every later roadmap stage is finished when SQL and project evidence meet role requirements; protect income and keep Kantar experience accurately represented.

## Exact next practical diagnostic

The historical exercise and `DE_CURRENT_STATE.md` agree that durable checkpoint/recovery is the immediate gap. Answer this one design question first; do not write code yet:

> Six JSON records are processed in batches of two. Batches 1 and 2 complete, then the job crashes during batch 3. What durable progress information would you save, where would you save it, and how would a restart avoid both skipping records and duplicating output if a batch’s output was written but its checkpoint update failed?

Use plain language or pseudocode. Your answer will determine the next diagnostic: design review first, then a small implementation and failure simulation. The checkpoint itself does not yet prove the design is complete.

## Sources and limitations

**Local evidence:** supplied Python export ZIP; `DE_CURRENT_STATE.md`; `process_record_exercise1.py`; `batch_process_exercise2.py`; project instructions. The project workspace mirror contained only `AGENTS.md` and an empty `sources/` folder.

**Current role/pay references checked 22 Nov 2026:**

- [Crowe — Junior Data Engineer, Hyderabad](https://crowe.wd12.myworkdayjobs.com/en-US/external_careers/job/Hyderabad-Telangana-India/Junior-Data-Engineer_R-51712-1) — 0–2 years and Microsoft-stack fundamentals.
- [Amgen — Associate Data Engineer, Hyderabad](https://careers.amgen.com/en/job/hyderabad/associate-data-engineer/87/102473130208) — Python/PySpark/Databricks pipeline, ETL/ELT, quality and cloud expectations.
- [Flexiple — Hyderabad Data Engineer salary estimate](https://flexiple.com/salary/data-engineer/hyderabad) and [JobSpri — Hyderabad estimate by experience](https://www.jobspri.com/salary-guide/data-engineer-salary-in-hyderabad) — third-party estimates with differing samples/methods; not guaranteed offers.
- [Michael Page — salary benchmark methodology](https://www.michaelpage.co.in/salary-benchmark-tool) — describes use of recent placements and advertised roles; specific individual outcomes still vary.

The assessment is a baseline, not a certification. The practical diagnostic is intentionally still open. No job application, resume, employment record, test run, or unprovided conversation was inspected.
