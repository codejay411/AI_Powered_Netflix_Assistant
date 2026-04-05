# from app.core.llm.llm_provider import llm

# response = llm.generate(
#     prompt="Say hello in one line",
#     system_prompt="You are a helpful assistant"
# )

# print(response)

# test_planner.py

# from app.core.orchestrator.planner import planner

# query = "Top 5 most watched movies"

# plan = planner.create_plan(query)

# print("Generated Plan:")
# print(plan)


# Executer.py
from app.core.orchestrator.planner import planner
from app.core.orchestrator.executor import executor

query = "Top 5 most watched movies"

plan = planner.create_plan(query)

result = executor.run(plan)

print("Final Output:")
print(result)