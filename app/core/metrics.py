import time

metrics = {
    "total_jobs": 0,
    "successful_jobs": 0,
    "failed_jobs": 0,
    "processing_times": []
}

def record_job_start():
    metrics["total_jobs"] += 1
    return time.time()

def record_job_success(start_time: float):
    metrics["successful_jobs"] += 1
    metrics["processing_times"].append(time.time() - start_time)

def record_job_failure():
    metrics["failed_jobs"] += 1

def get_metrics():
    avg_time = (
        sum(metrics["processing_times"]) / len(metrics["processing_times"])
        if metrics["processing_times"] else 0
    )
    return {
        "total_jobs": metrics["total_jobs"],
        "successful_jobs": metrics["successful_jobs"],
        "failed_jobs": metrics["failed_jobs"],
        "avg_processing_time_sec": round(avg_time, 2)
    }
