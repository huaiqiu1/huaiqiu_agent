from rag import generate_answer
from tools import search_tickets, analyze_logs
from tool_router import decide_tool

SESSION = {}

def agent_pipeline(query, session_id="default"):
    history = SESSION.get(session_id, [])

    decision = decide_tool(query)

    tool_res = ""
    if decision.get("use_tool"):
        if decision["tool"] == "search_tickets":
            tool_res = search_tickets(query)
        elif decision["tool"] == "analyze_logs":
            tool_res = analyze_logs(query)

    final_query = f"""
历史:{history[-2:]}
问题:{query}
工具:{tool_res}
"""

    result = generate_answer(final_query)

    history.append({"q":query,"a":result})
    SESSION[session_id]=history

    return {
        "decision":decision,
        "tool":tool_res,
        "result":result
    }