from openai import OpenAI
import os, json

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def decide_tool(query):
    prompt=f"""
判断是否调用工具：
问题:{query}

输出JSON:
{{"use_tool":true/false,"tool":"search_tickets/analyze_logs"}}
"""
    res=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )
    try:
        return json.loads(res.choices[0].message.content)
    except:
        return {"use_tool":False}