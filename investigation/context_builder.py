import json

def build_context(job_name):
    with open("data/job_metadata.json") as f:
        metadata = json.load(f)

    job_info = next(
        (j for j in metadata["jobs"] if j["job_name"] == job_name),
        None
    )

    return job_info