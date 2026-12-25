import os
from backend import run_travel_agent
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"


user_input= input("Enter your travel query: ")

response= run_travel_agent(user_input=user_input, thread_id="test_user")

print(response["answer"])