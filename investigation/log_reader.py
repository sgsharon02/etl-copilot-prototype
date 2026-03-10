def read_logs(job_name):
    path = f"data/logs/{job_name}.log"

    with open(path) as f:
        logs = f.read()

    return logs