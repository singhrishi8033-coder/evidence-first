"""Offline teaching tools. Only the three packaged, fictional cases are available."""
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

CASES = {c['id']: c for c in json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))}
mcp = FastMCP("Evidence First")

def case_for(case_id: str) -> dict[str, object]:
    if case_id not in CASES:
        raise ValueError("Use an ID from list_cases.")
    return CASES[case_id]

def event(c, i):
    time, source, detail = c["events"][i]
    return {"evidence":f"E{i+1}","time":time,"source":source,"detail":detail}

def choose(options, n):
    if not 1 <= n <= len(options):
        raise ValueError("Choice must be 1, 2 or 3.")
    return options[n-1]

@mcp.tool()
def list_cases() -> list[dict]:
    """List the three fictional review exercises."""
    return [{k:c[k] for k in ("id", "title", "source")} for c in CASES.values()]

@mcp.tool()
def open_case(case_id: str) -> dict[str, object]:
    """Show initial evidence. Ask the learner to choose a numbered action before revealing E4."""
    c = case_for(case_id)
    return {"question":c["question"],"events":[event(c,i) for i in range(3)],
            "choices":dict(enumerate(c["options"],1))}

@mcp.tool()
def reveal_record(case_id: str, first_choice: int) -> dict[str, object]:
    """Supply the learner's 1-based first choice to reveal E4 and numbered final actions."""
    c = case_for(case_id)
    return {"first_action":choose(c["options"],first_choice),"new_record":event(c,3),
            "choices":dict(enumerate(c["final"],1))}

@mcp.tool()
def review_decisions(case_id: str, first_choice: int, final_choice: int) -> dict[str, object]:
    """Compare both 1-based decisions to an authored teaching key and explain the evidence."""
    c = case_for(case_id)
    return {"first_action":choose(c["options"],first_choice),"final_action":choose(c["final"],final_choice),
            "initial_match":first_choice == c["initial"]+1,"final_match":final_choice == c["answer"]+1,
            "suggested_initial":c["options"][c["initial"]],"suggested_final":c["final"][c["answer"]],
            "reason":c["reason"],"follow_up":c["next"]}

if __name__ == "__main__":
    mcp.run(transport="stdio")
