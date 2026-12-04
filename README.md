# End-to-End Reporting Pipelines

A Python project for coordinating institutional reporting pipelines. Each report has its own pipeline under `src/`, while shared configuration, database connections, and logging live at the project root.

The first pipeline under development is **CBM008 faculty reporting**. Existing reporting transformations remain in SQL Server stored procedures; Python controls the execution sequence and connection lifecycle.

## Project structure

```text
e2e_data_pipeline/
├── src/
│   ├── cb8_faculty/
│   │   ├── __init__.py
│   │   └── orchestrator.py
│   └── enrollment/           # Future reporting pipeline area
├── .env                      # Local configuration; do not commit
├── .gitignore
├── config.py                 # Reads configuration settings
├── db_connection.py          # SQL Server connection and diagnostics
├── logger.py                 # Shared logging
├── main.py                   # Entry point
└── requirements.txt          # Python dependencies
```

The `src/` directory is intended to grow with additional reporting pipelines. The `enrollment/` directory is a placeholder; no implemented workflow is documented here yet.

## How it works

```text
main.py
  -> src/cb8_faculty/orchestrator.py
      -> db_connection.py
          -> SQL Server test database
              -> stored procedures in sequence
```

`main.py` starts the selected workflow. The CBM008 orchestrator runs the reporting steps. SQL Server retains the established business logic.

### CBM008 procedure sequence

The workflow has been developed around these procedures:

1. `dbo.PKCheck`: check source-table keys.
2. `dbo.step1_v2_BasicInfoCreation`: build the faculty basic-information working data.
3. `dbo.step2_v2_SalaryCreation`: calculate salary-related values.
4. `dbo.step3_v2_SalaryCreation_Manual`, additional salary-adjustment procedure,
5. `dbo.IntegrityCheck_2`: run integrity checks.
6. `dbo.ImportingScripts_2`: update existing CBM008 rows and refresh faculty appointment and supplement tables.


**Prerequisite:** `ImportingScripts_2` updates existing records in `CBM008`; it does not create the initial CBM008 population. For the test run, the base records for the reporting term must already be present in the test database.

## Getting started

### Requirements

- Python and a virtual environment
- Access to SQL Server and the required stored procedures/tables
- An appropriate Microsoft ODBC Driver for SQL Server
- Dependencies listed in `requirements.txt`

### Local setup (Windows)

From the repository root:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Set up the local `.env` values expected by `config.py` (for example, the SQL Server driver, server, database, and authentication settings). **Do not commit `.env`, passwords, or connection secrets.** Check `.gitignore` before pushing.

### Run

From the repository root, with the virtual environment active:

```powershell
python main.py
```

`main.py` currently calls the CBM008 orchestrator. Review the term code, dates, target database, and enabled procedures in the current code before running it. The term `202710` and dates `2026-09-01` through `2027-01-15` were used during development; they are examples, not universal defaults.

## Tests completed during development

- **Database Connectivity:** Verified successful connections between Python and SQL Server.
- **Stored Procedure Execution:** Successfully executed reporting procedures through Python.
- **Parameter Handling:** Verified that reporting term codes and date parameters are passed correctly.
- **Test Data Preparation:** Populated the test database with existing CBM008 records.
- **Data Processing:** Tested the execution of faculty basic-information and salary-processing procedures.
- **Data Integration:** Verified that changes to `CBM008_BasicInfo_2` are correctly reflected in `CBM008` through `ImportingScripts_2`.
- **Pipeline Orchestration:** Successfully executed the reorganized CBM008 pipeline through the project's main entry point.


## Next steps

- Add automated tests and checks for missing prerequisite tables or rows.
- Make report term, dates, and optional import/publishing behavior configurable.
- Add additional report-specific orchestrators under `src/` as workflows are developed.

## Development approach

Keep the project incremental: verify one database operation or stored procedure at a time, then incorporate it into the orchestrator. Avoid duplicating established SQL logic in Python unless there is a deliberate reason to migrate it.
