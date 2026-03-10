# ETL Production Support Copilot (Prototype)

This project demonstrates a **Production Support Copilot for ETL pipelines** using **VSCode Copilot + MCP (Model Context Protocol)**.

The goal is to automate **first-level investigation of ETL job failures** by combining:

- Log analysis
- Rule-based classification
- SOP retrieval
- AI explanation through Copilot

The system provides **investigation recommendations**, while keeping **humans in the loop for final decisions**.

---

# Problem Context

Our ETL system loads data from multiple upstream services. When jobs fail, engineers typically:

1. Identify the failed job
2. Search logs across multiple systems
3. Interpret error messages
4. Follow SOP troubleshooting steps
5. Determine next actions

Many failures are **repetitive**, but still require **15–45 minutes of manual investigation**.

This prototype demonstrates how **Copilot + MCP tools** can automate the first investigation step.

---

# High Level Architecture

```

Engineer (VSCode)
│
▼
Copilot Agent (LLM reasoning)
│
▼
MCP Server (Local Python)
│
▼
Investigation Engine
│
┌──────┼──────────────┐
▼      ▼              ▼
Logs   Rule Engine     SOP

```

### Responsibilities

**Copilot**
- Understands user queries
- Calls MCP tools
- Explains investigation results

**MCP Server**
- Exposes investigation tools to Copilot

**Investigation Engine**
- Retrieves logs
- Extracts signals
- Applies rules
- Loads SOPs

---

# Example Copilot Workflow

User asks in VSCode:

```

Investigate why the job customer_load failed.

```

Copilot:

1. Calls MCP tool `investigate_job_failure`
2. MCP server runs investigation engine
3. Rule engine classifies error
4. SOP steps are retrieved
5. Copilot explains the result

Example output:

```

The job failed due to a PRIMARY KEY constraint violation.

Root cause:
Duplicate records were inserted into dbo.customer_dim.

Recommended steps:

1. Run duplicate detection query
2. Validate upstream ingestion job
3. Remove duplicate records
4. Rerun the pipeline

```

---

# Project Structure

```

etl-copilot-prototype
│
├── mcp_server
│   ├── server.py
│   └── tools.py
│
├── investigation
│   ├── engine.py
│   ├── context_builder.py
│   ├── log_reader.py
│   ├── signal_extractor.py
│   └── rule_engine.py
│
├── rules
│   └── rules.yaml
│
├── sop
│   └── duplicate_records.md
│
├── data
│   ├── job_metadata.json
│   └── logs
│       └── customer_load.log
│
├── requirements.txt
└── README.md

```

---

# Setup Instructions

## 1. Clone Repository

```

git clone <repo-url>
cd etl-copilot-prototype

```

---

## 2. Create Virtual Environment

```

python -m venv .venv

```

Activate:

### Windows

```

.venv\Scripts\activate

```

### Mac/Linux

```

source .venv/bin/activate

```

---

## 3. Install Dependencies

```

pip install -r requirements.txt

```

If needed:

```

pip install mcp pyyaml

```

---

## 4. Configure MCP Server in VSCode

Create:

```

.vscode/mcp.json

````

Example configuration:

```json
{
  "servers": {
    "etl-support": {
      "command": ".venv\\Scripts\\python.exe",
      "args": ["-m", "mcp_server.server"]
    }
  }
}
````

Reload VSCode after creating this file.

---

# Running the Prototype

Open **Copilot Agent mode** in VSCode and ask:

```
Investigate why the job customer_load failed
```

Copilot will:

1. Discover the MCP tool
2. Call the investigation engine
3. Explain the root cause

---

# Investigation Flow

```
Copilot Query
      │
      ▼
MCP Tool
      │
      ▼
Context Builder
      │
      ▼
Log Reader
      │
      ▼
Signal Extraction
      │
      ▼
Rule Engine
      │
      ▼
SOP Retrieval
      │
      ▼
Structured Investigation Result
```

---

# Example Rule

`rules/rules.yaml`

```yaml
rules:
  - name: duplicate_record_failure
    match:
      error_pattern: "PRIMARY KEY constraint"
    classification: DQ_DM
    cause: duplicate_records
    sop: duplicate_records
```

---

# Future Improvements

This prototype demonstrates the basic architecture. Planned improvements include:

### Investigation Engine

* Extract structured signals from logs
* Support multiple ETL systems
* Integrate ETL metadata tables

### MCP Tools

* `list_failed_jobs`
* `get_incident_details`
* `search_similar_failures`

### Data Sources

* Splunk logs
* SSIS logs
* Ab Initio logs
* ETL metadata tables

### Incident Store

Persist investigation results for faster queries and historical analysis.

---

# Design Principles

This system follows several important design rules:

* **Rule-first investigation**
* **LLM for explanation, not decision making**
* **Human-in-the-loop recommendations**
* **Structured investigation results**

---

# Status

Prototype / proof of concept.

Currently supports:

* One job (`customer_load`)
* One rule
* One SOP
* Local log files

The architecture is designed to scale to **multiple ETL jobs and failure patterns**.

---

# License

Internal prototype.
