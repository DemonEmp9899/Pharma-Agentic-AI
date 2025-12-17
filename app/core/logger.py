import uuid
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def get_trace_id():
    return str(uuid.uuid4())

def log_event(trace_id: str, message: str):
    logging.info(f"[TRACE {trace_id}] {message}")
