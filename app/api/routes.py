from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import FileResponse
import os

from app.schemas.query import QueryRequest
from app.agents.master_agent import run_master_agent
from app.reports.report_builder import build_report
from app.reports.pdf_renderer import generate_pdf
from app.reports.dashboard_builder import build_dashboard_data
from app.core.job_store import create_job, get_job
from app.core.background_runner import run_analysis_job
from app.core.metrics import get_metrics
from app.core.logger import get_trace_id, log_event

router = APIRouter()

# --------------------------------------------------
# Basic query (raw agent output)
# --------------------------------------------------
@router.post("/query", operation_id="query_raw")
def process_query(request: QueryRequest):
    return run_master_agent(request.query)


# --------------------------------------------------
# Full analysis + PDF
# --------------------------------------------------
@router.post("/analyze", operation_id="analyze_query")
def analyze_query(request: QueryRequest):
    result = run_master_agent(request.query)

    intent = result["intent"]
    agent_results = result["agent_results"]

    report = build_report(agent_results, intent)

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    pdf_path = os.path.join(output_dir, "report.pdf")
    generate_pdf(report, pdf_path)

    return {
        "status": "success",
        "report": report,          # ✅ ADD THIS
        "pdf_path": pdf_path
    }



# --------------------------------------------------
# Dashboard data
# --------------------------------------------------
@router.post("/dashboard", operation_id="dashboard_data")
def get_dashboard(request: QueryRequest):
    result = run_master_agent(request.query)

    report = build_report(
        result["agent_results"],
        result["intent"]
    )

    dashboard = build_dashboard_data(report)

    return {
        "intent": result["intent"],
        "dashboard": dashboard
    }


# --------------------------------------------------
# Download last generated PDF
# --------------------------------------------------
@router.get("/download/pdf", operation_id="download_pdf")
def download_pdf():
    pdf_path = os.path.join("output", "report.pdf")

    if not os.path.exists(pdf_path):
        return {"error": "PDF not generated yet"}

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="Drug_Repurposing_Report.pdf"
    )


# --------------------------------------------------
# Async analysis (background job)
# --------------------------------------------------
@router.post("/analyze/async", operation_id="analyze_query_async")
def analyze_async(request: QueryRequest, background_tasks: BackgroundTasks):
    trace_id = get_trace_id()
    log_event(trace_id, f"Received query: {request.query}")

    job_id = create_job()
    log_event(trace_id, f"Job created: {job_id}")

    background_tasks.add_task(run_analysis_job, job_id, request.query)

    return {
        "job_id": job_id,
        "trace_id": trace_id,
        "status": "running"
    }


# --------------------------------------------------
# Job status
# --------------------------------------------------
@router.get("/jobs/{job_id}", operation_id="job_status")
def get_job_status(job_id: str):
    job = get_job(job_id)
    if not job:
        return {"error": "Job not found"}
    return job


# --------------------------------------------------
# System metrics
# --------------------------------------------------
@router.get("/metrics", operation_id="system_metrics")
def system_metrics():
    return get_metrics()
