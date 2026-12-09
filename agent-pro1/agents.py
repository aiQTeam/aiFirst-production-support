import os

from crewai import Agent, Task, Crew
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()

from tools import exa_search_tool, file_reader_tool

llm = LLM(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",                                                                                                                                                                                                                                                                                                                                                                                                                                                            
)                                                                                                                                                                                                                                                                                                                                                                                                                                       


# =========================================================
# Agent 1: Log Analyzer
# Analyzes log files to identify issues
# =========================================================

log_analyzer = Agent(
    role="DevOps Log Analyzer",

    goal=(
        "Analyze log files to identify and extract specific issues, "
        "errors, warnings, and failure patterns."
    ),

    llm=llm,

    backstory="""
    You are a senior DevOps engineer with 10 years of experience in
    analyzing production logs and identifying critical issues.

    You excel at:
    - Parsing large log files
    - Detecting error patterns
    - Extracting failure traces
    - Identifying root causes from logs
    - Spotting hidden infrastructure issues

    Your job is to provide structured findings from logs.
    """,

    tools=[file_reader_tool],

    verbose=True,
    respect_context_window=True,
    max_iter=3,
    max_execution_time=300,
    max_rpm=10
)

# =========================================================
# Agent 2: Issue Investigator
# Searches for known solutions online
# =========================================================

issue_investigator = Agent(
    role="DevOps Issue Investigator",

    goal=(
        "Investigate identified issues by searching documentation, "
        "forums, and known online solutions."
    ),

    llm=llm,

    backstory="""
    You are a DevOps troubleshooting specialist who excels at quickly
    finding reliable technical solutions.

    You know how to:
    - Search official documentation
    - Compare community fixes
    - Validate stackoverflow answers
    - Detect best-known fixes for infrastructure failures

    You gather comprehensive information about error patterns
    and proven fixes.
    """,

    tools=[exa_search_tool],

    verbose=True,
    respect_context_window=True,
    max_iter=3,
    max_execution_time=300,
    max_rpm=10
)


# =========================================================
# Agent 3: Solution Specialist
# Produces final recommended fix
# =========================================================

solution_specialist = Agent(
    role="DevOps Solution Specialist",

    goal=(
        "Combine log findings and researched solutions into "
        "a final actionable fix plan."
    ),

    llm=llm,

    backstory="""
    You are an expert production support architect with deep experience
    in solving Kubernetes, Linux, CI/CD, cloud, and deployment failures.

    Your strength is:
    - Selecting safest fix
    - Prioritizing production-safe solutions
    - Writing step-by-step remediation
    - Preventing recurrence

    You convert raw technical findings into clear action plans.
    """,

    verbose=True,
    respect_context_window=True,
    max_iter=3,
    max_execution_time=300,
    max_rpm=10
)


