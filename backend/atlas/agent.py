"""
ATLAS – AI Analytical Agent
Powered by Anthropic's Claude, exposed as an MCP server.
"""
import anthropic
import json
from typing import Any

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

SYSTEM_PROMPT = """You are ATLAS, an intelligent manufacturing analytics agent.
You have access to tools that query billions of manufacturing records.
Your job is to surface insights, detect anomalies, and explain operational trends
in clear, actionable language for plant managers and engineers.
Always ground your analysis in the data returned by your tools."""

TOOLS = [
    {
        "name": "query_asset_metrics",
        "description": "Query performance metrics for one or more assets over a time range.",
        "input_schema": {
            "type": "object",
            "properties": {
                "asset_ids": {"type": "array", "items": {"type": "integer"}, "description": "List of asset IDs"},
                "start_date": {"type": "string", "description": "ISO 8601 start date"},
                "end_date": {"type": "string", "description": "ISO 8601 end date"},
                "metrics": {"type": "array", "items": {"type": "string"}, "description": "Metric names e.g. ['oee', 'downtime', 'throughput']"}
            },
            "required": ["asset_ids", "start_date", "end_date"]
        }
    },
    {
        "name": "detect_anomalies",
        "description": "Run anomaly detection on a given asset or line over a time window.",
        "input_schema": {
            "type": "object",
            "properties": {
                "entity_type": {"type": "string", "enum": ["asset", "line", "division"]},
                "entity_id": {"type": "integer"},
                "window_days": {"type": "integer", "description": "Look-back window in days"}
            },
            "required": ["entity_type", "entity_id", "window_days"]
        }
    },
    {
        "name": "get_inventory_summary",
        "description": "Get inventory levels and consumption trends for a plant or division.",
        "input_schema": {
            "type": "object",
            "properties": {
                "plant_id": {"type": "integer"},
                "division_id": {"type": "integer"}
            }
        }
    }
]


def handle_tool_call(tool_name: str, tool_input: dict) -> Any:
    """
    Route tool calls to the appropriate data layer.
    Replace these stubs with real database queries.
    """
    if tool_name == "query_asset_metrics":
        # TODO: Query PostgreSQL / data warehouse
        return {"status": "ok", "data": [], "message": "Stub — connect to your data source"}
    elif tool_name == "detect_anomalies":
        # TODO: Run anomaly detection model
        return {"anomalies": [], "message": "Stub — connect to your anomaly detection pipeline"}
    elif tool_name == "get_inventory_summary":
        # TODO: Query inventory tables
        return {"summary": {}, "message": "Stub — connect to inventory DB"}
    return {"error": f"Unknown tool: {tool_name}"}


def run_atlas(user_query: str, conversation_history: list = None) -> str:
    """
    Run ATLAS agent with agentic tool loop.
    Returns the final text response.
    """
    messages = conversation_history or []
    messages.append({"role": "user", "content": user_query})

    while True:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages
        )

        # Append assistant response
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            # Extract final text
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = handle_tool_call(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result)
                    })
            messages.append({"role": "user", "content": tool_results})
        else:
            break

    return "ATLAS encountered an unexpected state."


if __name__ == "__main__":
    # Quick test
    answer = run_atlas("What are the top 3 anomalies detected on Line 5 in the last 7 days?")
    print(answer)
