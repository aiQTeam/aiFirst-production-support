from crewai import Task
from agents import log_analyzer, issue_investigator, solution_specialist


# =========================================================
# Task 1: Extract issues from logs
# =========================================================

extract_log_issues_task = Task(
    description="""
    Read the provided log file and extract:
    - errors
    - warnings
    - failure traces
    - possible root cause

    Log file: {log_file}
    """,

    expected_output="""
    Structured issue report with extracted log errors.
    """,

    agent=log_analyzer
)


# =========================================================
# Task 2: Investigate issue online
# =========================================================

investigate_issue_task = Task(
    description="""
    Research known causes and fixes for extracted errors.
    Use documentation and trusted sources.
    """,

    expected_output="""
    List of possible known fixes with references.
    """,

    agent=issue_investigator
)


# =========================================================
# Task 3: Final solution
# =========================================================

final_solution_task = Task(
    description="""
    Combine log analysis and researched findings.

    Produce:
    - final root cause
    - exact fix steps
    - prevention recommendations
    """,

    expected_output="""
    Final production-ready remediation plan.
    """,

    agent=solution_specialist
)