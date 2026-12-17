import requests
import time
import numpy as np

latencies = []
API = "https://abhi-api.vercel.app/api/game/dare?ref=freepublicapis.com"


request_count = int(input("Number of requests: "))
if request_count <= 0:
    raise ValueError("Requests can't be less than 1")
sequence_time_start = time.perf_counter()
for count in range(request_count):
    start_time = time.perf_counter()
    response = requests.get(API, timeout=5)
    end_time = time.perf_counter()
    latency = end_time - start_time
    latencies.append(round(latency, 3))
sequence_time_end = time.perf_counter()
print(latencies)
print(f"Max :{max(latencies)} s")
print(f"Min :{min(latencies)} s")
print(f"p50: {round(np.percentile(latencies,50),3)} s")
print(f"p95: {round(np.percentile(latencies,95),3)} s")
print(f"p99: {round(np.percentile(latencies,99),3)} s")
print(
    f"Throughput: {round(request_count/(sequence_time_end-sequence_time_start),3)} requests/seconds"
)

# https://abhi-api.vercel.app/api/game/dare?ref=freepublicapis.com
#  py API_latency_logger_cli.py
