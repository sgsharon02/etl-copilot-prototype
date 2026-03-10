import yaml

def apply_rules(job_name, logs):
    with open("rules/rules.yaml") as f:
        rules = yaml.safe_load(f)["rules"]

    for rule in rules:
        if rule["match"]["job"] == job_name and rule["match"]["error_pattern"] in logs:
            return rule

    return None