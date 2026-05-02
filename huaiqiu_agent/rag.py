from openai import OpenAI
import os
from milvus_store import search

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_embedding(text):
    return client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    ).data[0].embedding

def generate_answer(query):
    emb = get_embedding(query)
    context = search(emb)

    prompt = f"""
根据以下信息回答问题：

{context}

问题：
{query}
"""

    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    ).choices[0].message.content