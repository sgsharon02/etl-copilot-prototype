from mcp.server.fastmcp import FastMCP
from mcp_server.tools import investigate_job_failure

mcp = FastMCP("etl-support-copilot")


@mcp.tool()
def investigate_job_failure_tool(job_name: str):
    """
    Investigate why an ETL job failed.
    """
    return investigate_job_failure(job_name)


if __name__ == "__main__":
    mcp.run()