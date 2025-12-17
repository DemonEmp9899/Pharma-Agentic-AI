from app.agents.master_agent import run_master_agent
from app.reports.report_builder import build_report
from app.core.job_store import complete_job, fail_job
from app.core.metrics import (
    record_job_start,
    record_job_success,
    record_job_failure
)

def run_analysis_job(job_id: str, query: str):
    start_time = record_job_start()
    try:
        result = run_master_agent(query)
        report = build_report(result["agent_results"])

        complete_job(job_id, {
            "intent": result["intent"],
            "report": report
        })

        record_job_success(start_time)
    except Exception as e:
        record_job_failure()
        fail_job(job_id, str(e))