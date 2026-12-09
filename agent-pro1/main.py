from crewai import Crew, Process
from agents import log_analyzer, issue_investigator, solution_specialist
from tasks import extract_log_issues_task, investigate_issue_task, final_solution_task


# =========================================================
# Create Crew
# =========================================================

crew = Crew(
    agents=[
        log_analyzer,
        issue_investigator,
        solution_specialist
    ],

    tasks=[
        extract_log_issues_task,
        investigate_issue_task,
        final_solution_task
    ],

    process=Process.sequential,
    verbose=True
)


# =========================================================
# Run Crew
# =========================================================

if __name__ == "__main__":

    print("\n========== LOG ANALYSIS STARTED ==========\n")

    result = crew.kickoff(inputs={
        "log_file": "kubernetes_deployment_error.log"
    })

    print("\n========== FINAL RESULT ==========\n")
    print(result)