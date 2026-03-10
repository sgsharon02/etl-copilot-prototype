def extract_signals(logs):
    if "PRIMARY KEY constraint" in logs:
        return {
            "error_type": "PRIMARY_KEY_VIOLATION"
        }

    return {"error_type": "UNKNOWN"}