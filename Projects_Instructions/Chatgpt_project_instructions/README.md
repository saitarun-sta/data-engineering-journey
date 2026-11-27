# DATA ENGINEERING CAREER TRANSITION
## Complete Learning Roadmap & Progress Tracker

**Location:** Hyderabad, India  
**Career Goal:** Become an independent, job-ready Data Engineer  
**Salary Ambition:** ₹14–18+ LPA (target, not guaranteed)  
**Primary Cloud:** Microsoft Azure  
**Secondary Cloud:** AWS (after Azure fundamentals and project implementation)

---

# 1. HOW TO USE THIS ROADMAP

This document represents the complete learning journey, from Python foundations to production-level Data Engineering.

It is the permanent roadmap. Update the progress statuses as learning progresses.

### Learning status definitions

| Status | Meaning |
|---|---|
| NOT STARTED | Not yet studied |
| INTRODUCED | Concept explained and understood at an introductory level |
| PRACTISED | Exercises attempted |
| APPLIED | Used independently in practical work |
| REVIEWED | Reassessed successfully |
| STRONG | Repeatedly demonstrated independent understanding |

Never mark a concept strong just because it was explained or demonstrated by ChatGPT.

### Learning method

**Learn → Understand → Recall → Practise → Build → Debug → Explain → Review → Apply**

---

# 2. PHASE 1 — PYTHON FOUNDATIONS

**Current stage: In progress**

Working curriculum estimate: approximately 65–70% covered, based on historical conversation evidence. This is not a mastery score.

## 2.1 Python Fundamentals

- [x] Variables and assignment
- [x] Data types
- [x] Type conversion
- [x] Operators
- [x] Strings and string methods
- [x] String formatting and f-strings
- [x] Conditions and Boolean logic
- [x] Loops (`for`, `while`)
- [x] `range()`
- [x] Lists
- [x] Tuples
- [x] Dictionaries
- [x] Sets
- [x] Indexing and slicing
- [x] Mutability and immutability
- [x] References and copying
- [x] List and dictionary comprehensions

## 2.2 Functions and Programming Logic

- [x] Function definition and calling
- [x] Parameters and arguments
- [x] Return values
- [x] Scope and local variables
- [x] Default arguments
- [x] `*args` and `**kwargs`
- [x] Argument unpacking
- [x] Function composition
- [] Recursion fundamentals
- [ ] More independent problem-solving practice

## 2.3 Files and Data Processing

- [x] File handling
- [x] File paths
- [x] `pathlib`
- [x] Reading and writing files
- [x] CSV reading with `csv.reader`
- [x] CSV reading with `csv.DictReader`
- [x] CSV writing with `csv.writer`
- [x] CSV writing with `csv.DictWriter`
- [x] JSON parsing using `json.loads`
- [x] JSON reading and writing
- [x] Data validation
- [x] Normalisation
- [x] Valid and rejected records
- [x] Error collection
- [x] Batch creation
- [x] Batch processing
- [x] Dataset processing

## 2.4 Error Handling and Advanced Python

- [x] Exceptions
- [x] `try` and `except`
- [x] `else` and `finally`
- [x] Raising exceptions
- [x] Exception propagation
- [x] Iterators
- [x] Generators
- [x] `yield`
- [x] Generator expressions
- [x] Decorators
- [x] `functools.wraps`
- [ ] Custom exceptions in depth
- [ ] Context managers in depth
- [ ] Custom iterator implementation

## 2.5 Remaining Python Engineering Skills

- [ ] Modules and imports
- [ ] Packages and project structure
- [ ] Virtual environments (`venv`)
- [ ] Dependency management
- [ ] Object-oriented programming
- [ ] Classes and objects
- [ ] Inheritance and composition
- [ ] Type hints
- [ ] Automated testing with `pytest`
- [ ] Logging with Python `logging`
- [ ] Debugging techniques
- [ ] Configuration and environment variables
- [ ] Clean and maintainable code
- [ ] Time and space complexity
- [ ] Integrated Python ETL exercise
- [ ] Durable checkpoints and recovery
- [ ] Idempotency and duplicate prevention

**Phase completion goal:** Independently write, test, debug and explain Python programs that read, validate, transform and process datasets.

---

# 3. PHASE 2 — GIT, GITHUB AND LINUX

**Status: Not started / requires verification**

## 3.1 Git and GitHub

- [ ] What Git is and why it is needed
- [ ] Repository fundamentals
- [ ] `git init`
- [ ] `git status`
- [ ] `git add`
- [ ] `git commit`
- [ ] `git log`
- [ ] `.gitignore`
- [ ] Branches
- [ ] Merge fundamentals
- [ ] Resolving merge conflicts
- [ ] GitHub repositories
- [ ] Push and pull
- [ ] README documentation
- [ ] Project version control

## 3.2 Linux and Command Line

- [ ] Terminal fundamentals
- [ ] Directory navigation
- [ ] File and folder operations
- [ ] Permissions
- [ ] Processes
- [ ] Environment variables
- [ ] Pipes and redirection
- [ ] Useful shell commands
- [ ] Running Python scripts from the terminal
- [ ] Basic Bash scripting

**Phase completion goal:** Maintain projects using GitHub and comfortably operate a Linux command line.

---

# 4. PHASE 3 — SQL FUNDAMENTALS

**Status: Not started / requires verification**

SQL is one of the highest-priority skills for Data Engineering interviews.

## 4.1 SQL Basics

- [ ] Database fundamentals
- [ ] Tables, rows and columns
- [ ] Data types
- [ ] SELECT
- [ ] WHERE
- [ ] DISTINCT
- [ ] ORDER BY
- [ ] LIMIT
- [ ] INSERT
- [ ] UPDATE
- [ ] DELETE
- [ ] NULL handling
- [ ] CASE statements
- [ ] Aggregate functions
- [ ] GROUP BY
- [ ] HAVING

## 4.2 SQL Joins and Querying

- [ ] INNER JOIN
- [ ] LEFT JOIN
- [ ] RIGHT JOIN
- [ ] FULL OUTER JOIN
- [ ] CROSS JOIN
- [ ] Self joins
- [ ] Subqueries
- [ ] Correlated subqueries
- [ ] Common Table Expressions (CTEs)
- [ ] UNION and UNION ALL
- [ ] EXISTS and NOT EXISTS

## 4.3 Advanced SQL

- [ ] Window functions
- [ ] ROW_NUMBER
- [ ] RANK and DENSE_RANK
- [ ] LAG and LEAD
- [ ] PARTITION BY
- [ ] Running totals
- [ ] Deduplication
- [ ] Top-N problems
- [ ] Date and time functions
- [ ] String functions
- [ ] Conditional aggregation
- [ ] Complex analytical queries

**Phase completion goal:** Independently solve practical SQL problems and explain query execution and results.

---

# 5. PHASE 4 — POSTGRESQL AND DATABASE ENGINEERING

**Status: Upcoming**

- [ ] PostgreSQL installation and setup
- [ ] Database and schema management
- [ ] Tables and constraints
- [ ] Primary keys
- [ ] Foreign keys
- [ ] Unique and check constraints
- [ ] Transactions
- [ ] ACID properties
- [ ] Indexes
- [ ] Query execution plans
- [ ] EXPLAIN
- [ ] EXPLAIN ANALYZE
- [ ] Query optimisation
- [ ] Database performance
- [ ] Connection management
- [ ] Python and PostgreSQL integration

**Phase completion goal:** Design and query a relational database and understand basic performance optimisation.

---

# 6. PHASE 5 — DATA MODELLING

**Status: Upcoming**

## 6.1 Database Design

- [ ] Database normalisation
- [ ] First, Second and Third Normal Forms
- [ ] Relationships
- [ ] Primary and foreign keys
- [ ] Entity Relationship Diagrams
- [ ] Data integrity

## 6.2 Analytical Data Modelling

- [ ] OLTP versus OLAP
- [ ] Star schema
- [ ] Snowflake schema
- [ ] Fact tables
- [ ] Dimension tables
- [ ] Grain
- [ ] Surrogate keys
- [ ] Natural keys
- [ ] Slowly Changing Dimensions
- [ ] SCD Type 1
- [ ] SCD Type 2
- [ ] Data warehouse fundamentals

**Phase completion goal:** Design analytical models suitable for reporting and large-scale data processing.

---

# 7. PHASE 6 — PANDAS AND DATA TRANSFORMATION

**Status: Upcoming**

- [ ] NumPy fundamentals
- [ ] Pandas Series
- [ ] DataFrames
- [ ] Reading CSV and JSON
- [ ] Inspecting datasets
- [ ] Selecting and filtering
- [ ] Missing values
- [ ] Data cleaning
- [ ] Type conversion
- [ ] Grouping and aggregation
- [ ] Merge and join
- [ ] Concatenation
- [ ] Duplicate handling
- [ ] Date processing
- [ ] Vectorisation
- [ ] Performance considerations
- [ ] Large dataset handling

**Phase completion goal:** Independently clean, transform and analyse structured datasets using Python.

---

# 8. PHASE 7 — ETL AND DATA ENGINEERING FUNDAMENTALS

**Status: Upcoming**

- [ ] What Data Engineering is
- [ ] ETL versus ELT
- [ ] Data ingestion
- [ ] Batch processing
- [ ] Streaming fundamentals
- [ ] Source and destination systems
- [ ] Data pipelines
- [ ] Data quality
- [ ] Schema validation
- [ ] Data contracts
- [ ] Incremental loading
- [ ] Full versus incremental loads
- [ ] CDC fundamentals
- [ ] Idempotency
- [ ] Checkpointing and recovery
- [ ] Retries and failure handling
- [ ] Late-arriving data
- [ ] Schema evolution
- [ ] File formats: CSV, JSON, Parquet and Avro
- [ ] Partitioning
- [ ] Compression
- [ ] Data pipeline monitoring

**Phase completion goal:** Understand how reliable production data pipelines are designed and operated.

---

# 9. PHASE 8 — FLAGSHIP PROJECT

## Market Research Data Platform

**Status: Progressive development planned**

Build one evolving project using synthetic market-research data. Never use confidential Kantar data.

### Business scenario

Simulate a market research platform containing:

- Countries
- Survey waves
- Respondents
- Questions
- Answers
- Weights
- Missing and invalid values
- Duplicate records
- Late-arriving records
- Schema changes

### Project evolution

**V1 — Python and PostgreSQL**

- [ ] Generate synthetic datasets
- [ ] Read CSV and JSON
- [ ] Validate records
- [ ] Separate valid and rejected records
- [ ] Load data into PostgreSQL
- [ ] Create relational and analytical models

**V2 — Pandas ETL**

- [ ] Build transformation pipelines
- [ ] Data cleaning
- [ ] Data quality checks
- [ ] Incremental processing
- [ ] Logging and error handling

**V3 — PySpark**

- [ ] Convert processing to PySpark
- [ ] DataFrame transformations
- [ ] Distributed processing
- [ ] Partitioning
- [ ] Performance benchmarking against Pandas

**V4 — Airflow**

- [ ] DAG fundamentals
- [ ] Task dependencies
- [ ] Scheduling
- [ ] Retries
- [ ] Backfills
- [ ] Pipeline monitoring

**V5 — Docker**

- [ ] Container fundamentals
- [ ] Dockerfiles
- [ ] Images and containers
- [ ] Docker Compose
- [ ] Containerise the pipeline

**V6 — Azure**

- [ ] Azure fundamentals
- [ ] Azure Data Lake Storage Gen2
- [ ] Azure Data Factory
- [ ] Azure Databricks
- [ ] Delta Lake
- [ ] Cloud ingestion
- [ ] Cloud transformation
- [ ] Pipeline orchestration

**V7 — Production hardening**

- [ ] Testing
- [ ] Data quality
- [ ] Logging
- [ ] Monitoring
- [ ] Security and permissions
- [ ] Idempotency
- [ ] Recovery
- [ ] Performance optimisation
- [ ] CI/CD
- [ ] Cost optimisation
- [ ] Documentation

Later scale target: benchmark against datasets of 200K+ rows per country, increasing scale based on actual performance needs.

---

# 10. PHASE 9 — PYSPARK AND DISTRIBUTED PROCESSING

**Status: Upcoming**

- [ ] Distributed computing fundamentals
- [ ] Apache Spark architecture
- [ ] Driver and executors
- [ ] SparkSession
- [ ] RDD fundamentals
- [ ] DataFrames
- [ ] Transformations and actions
- [ ] Lazy evaluation
- [ ] Narrow and wide transformations
- [ ] Joins
- [ ] Aggregations
- [ ] Window functions
- [ ] Partitioning and shuffling
- [ ] Caching
- [ ] Performance optimisation
- [ ] File formats
- [ ] Handling large datasets

**Phase completion goal:** Build and optimise distributed data transformations.

---

# 11. PHASE 10 — AIRFLOW AND ORCHESTRATION

**Status: Upcoming**

- [ ] Workflow orchestration
- [ ] DAGs
- [ ] Tasks and dependencies
- [ ] Operators
- [ ] Scheduling
- [ ] Sensors
- [ ] Retries
- [ ] Backfills
- [ ] Task failure handling
- [ ] Monitoring
- [ ] Pipeline dependencies
- [ ] Production workflow design

**Phase completion goal:** Schedule, coordinate and monitor dependable data pipelines.

---

# 12. PHASE 11 — DOCKER AND DEPLOYMENT

**Status: Upcoming**

- [ ] Containers
- [ ] Images
- [ ] Dockerfiles
- [ ] Volumes
- [ ] Networks
- [ ] Docker Compose
- [ ] Environment configuration
- [ ] Containerising Python applications
- [ ] Running Airflow and database services
- [ ] Deployment fundamentals

**Phase completion goal:** Package and run data engineering applications consistently.

---

# 13. PHASE 12 — AZURE DATA ENGINEERING

**Primary cloud platform**

- [ ] Cloud computing fundamentals
- [ ] Azure subscriptions and resource groups
- [ ] Azure Storage
- [ ] ADLS Gen2
- [ ] Azure Data Factory
- [ ] Linked services and datasets
- [ ] Pipelines and activities
- [ ] Triggers
- [ ] Integration Runtime
- [ ] Azure Databricks
- [ ] Delta Lake
- [ ] Data Lake architecture
- [ ] Cloud ETL/ELT
- [ ] Access control and IAM
- [ ] Monitoring
- [ ] Cost management
- [ ] Deployment and CI/CD

**Phase completion goal:** Build, deploy and explain an end-to-end cloud data pipeline using Azure.

---

# 14. PHASE 13 — PRODUCTION ENGINEERING

**Status: Upcoming**

- [ ] Production architecture
- [ ] Modular application design
- [ ] Configuration management
- [ ] Secrets management
- [ ] Logging and observability
- [ ] Unit and integration testing
- [ ] Data quality monitoring
- [ ] Idempotency
- [ ] Checkpoint recovery
- [ ] Retry and failure strategies
- [ ] Schema evolution
- [ ] Performance tuning
- [ ] Security
- [ ] CI/CD
- [ ] Scalability
- [ ] Reliability
- [ ] Disaster recovery
- [ ] Cost optimisation
- [ ] Technical documentation
- [ ] System design

**Phase completion goal:** Understand how to operate reliable, maintainable production data systems.

---

# 15. PHASE 14 — AWS EQUIVALENTS

**Status: Later, after Azure**

Learn equivalent AWS services rather than studying both clouds simultaneously.

- [ ] AWS fundamentals
- [ ] S3
- [ ] IAM
- [ ] Glue
- [ ] Athena
- [ ] Redshift
- [ ] EMR
- [ ] Step Functions
- [ ] CloudWatch
- [ ] AWS data pipeline architecture

**Phase completion goal:** Understand how Azure engineering concepts map to AWS.

---

# 16. INTERVIEW PREPARATION — PARALLEL TRACK

Interview preparation starts from the beginning, not after completing the roadmap.

## Python interviews

- [ ] Core Python questions
- [ ] Collections
- [ ] Functions
- [ ] File handling
- [ ] CSV and JSON
- [ ] Exception handling
- [ ] Generators
- [ ] Debugging
- [ ] Practical coding exercises

## Practical DSA

Keep this limited and relevant. Do not create a separate competitive-programming learning phase.

- [ ] Lists and arrays
- [ ] Dictionaries
- [ ] Sets
- [ ] Strings
- [ ] Frequency counting
- [ ] Searching and sorting
- [ ] Stacks and queues
- [ ] Basic recursion
- [ ] Time and space complexity

## SQL interviews

- [ ] Query writing
- [ ] Joins
- [ ] Aggregations
- [ ] Subqueries and CTEs
- [ ] Window functions
- [ ] Deduplication
- [ ] Analytical scenarios
- [ ] Query optimisation

## Data Engineering interviews

- [ ] ETL and ELT
- [ ] Data warehouse concepts
- [ ] Data modelling
- [ ] Incremental loads
- [ ] CDC
- [ ] Idempotency
- [ ] Checkpointing
- [ ] Spark
- [ ] Airflow
- [ ] Cloud architecture
- [ ] Production troubleshooting
- [ ] System design

## Behavioural and career preparation

- [ ] Resume preparation
- [ ] LinkedIn positioning
- [ ] Project explanation
- [ ] Kantar experience positioning
- [ ] Career transition explanation
- [ ] Mock interviews
- [ ] Salary negotiation
- [ ] Job description analysis

---

# 17. CAREER AND INTERNATIONAL OPPORTUNITIES

Primary target: Hyderabad and other suitable Indian technology markets.

Career objectives:
- Transition from data processing into Data Engineering.
- Target ₹14–18+ LPA as an ambition.
- Build genuine engineering experience.
- Improve work-life balance.
- Explore international opportunities when technically and financially ready.

Later research destinations:
- Germany
- Netherlands
- Ireland
- Switzerland

Evaluate current job demand, salary after tax, cost of living, language requirements, visa sponsorship and settlement rules using current official sources.

---

# 18. NON-NEGOTIABLE LEARNING RULES

1. Do not redesign the roadmap unnecessarily.
2. Do not jump between technologies because of trends.
3. Finish the essential foundations before advanced tools.
4. Do not memorise code without understanding it.
5. Practise independently.
6. Build one evolving flagship project.
7. Keep interview preparation active.
8. Do not equate lessons completed with job readiness.
9. Verify progress using actual attempts and project evidence.
10. Update DE_CURRENT_STATE.md after meaningful learning sessions.

## TECHNOLOGIES TO DEFER

Do not introduce these prematurely:

- Kafka
- Snowflake
- dbt
- Databricks advanced ecosystem beyond the Azure project requirements
- Kubernetes
- Terraform

Introduce them only when target roles, project requirements or genuine engineering needs justify them.

---

# 19. FINAL CAREER OBJECTIVE

Become an independent and employable Data Engineer who can:

- Write reliable Python applications.
- Solve SQL problems independently.
- Design relational and analytical data models.
- Build ETL and ELT pipelines.
- Process large datasets.
- Orchestrate workflows.
- Work with cloud data platforms.
- Debug production failures.
- Build reliable and maintainable systems.
- Explain technical decisions confidently in interviews.

**The goal is not to complete every checkbox. The goal is to demonstrate the skills required to perform the job.**