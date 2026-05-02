import autogen

assistant = autogen.AssistantAgent("assistant")
user = autogen.UserProxyAgent("user")

def run(q):
    user.initiate_chat(assistant, message=q)