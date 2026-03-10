from investigation.engine import investigate

def investigate_job_failure(job_name: str):
    result = investigate(job_name)
    return result