import json

def search_tickets(query):
    with open("data/tickets.json","r") as f:
        data=json.load(f)
    return [t for t in data if query in t["title"] or query in t["content"]]

def analyze_logs(query):
    with open("data/logs.txt") as f:
        logs=f.read()
    if "timeout" in logs:
        return "数据库超时"
    if "token" in logs:
        return "认证问题"
    return "正常"