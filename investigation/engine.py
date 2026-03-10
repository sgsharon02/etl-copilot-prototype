from .context_builder import build_context
from .log_reader import read_logs
from .signal_extractor import extract_signals
from .rule_engine import apply_rules


def investigate(job_name):

    context = build_context(job_name)
    logs = read_logs(job_name)
    signals = extract_signals(logs)

    rule = apply_rules(job_name, logs)

    if not rule:
        return {
            "job": job_name,
            "classification": "UNKNOWN",
            "cause": "Unknown error",
            "evidence": logs[:200]
        }

    with open(f"sop/{rule['sop']}.md") as f:
        sop = f.read()

    return {
        "job": job_name,
        "error_type": signals["error_type"],
        "classification": rule["classification"],
        "cause": rule["cause"],
        "evidence": logs[:200],
        "sop": sop
    }