from agents.research_agent import run_agent
import time

start_time = time.perf_counter()
answer = run_agent("RAG")
end_time = time.perf_counter()

print(answer)
print((end_time-start_time)*1000)