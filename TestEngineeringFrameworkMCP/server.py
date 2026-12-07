#from mcp.server.fastmcp import FastMCP
from mcp.server.mcpserver import MCPServer
from agents.requirement_agent import RequirementAgent
from agents.testcase_agent import TestCaseAgent
from agents.review_agent import ReviewAgent
from agents.automation_agent import AutomationAgent
from agents.traceability_agent import TraceabilityAgent

mcp = MCPServer(
    "Agentic-Test-Engineering"
)

@mcp.tool()
def generate_test_assets(
    requirement: str
) -> str:
    """
    Generate Test Assets
    """

    analysis = RequirementAgent.analyze(
        requirement
    )

    testcases = TestCaseAgent.generate(
        requirement
    )

    review = ReviewAgent.review(
        testcases
    )

    automation = (
        AutomationAgent.create_script(
            requirement
        )
    )

    rtm = TraceabilityAgent.generate(
        requirement,
        testcases
    )

    return f"""
========================
ANALYSIS
========================

{analysis}

========================
TEST CASES
========================

{testcases}

========================
REVIEW
========================

{review}

========================
AUTOMATION
========================

{automation}

========================
RTM
========================

{rtm}
"""

if __name__ == "__main__":
    mcp.run()

   