import requests
import time
import numpy as np
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

latencies = []
error = 0
API = "https://abhi-api.vercel.app/api/game/dare?ref=freepublicapis.com"


try:
    request_count = int(input("Number of requests: "))
    if request_count <= 0:
        raise ValueError("Requests can't be less than 1")

except ValueError as e:
    print(f"Invalid input: {e}")
except (EOFError, KeyboardInterrupt):
    print("\nInput cancelled.")
    raise SystemExit(1)


# for i in range(request_count):
def get_api_response(request_id):
    try:
        start_time = time.perf_counter()
        response = requests.get(API, timeout=5)
        response.raise_for_status()
        end_time = time.perf_counter()
        latency = end_time - start_time
        latencies.append(round(latency, 3))
        return latency, request_id
    except requests.exceptions.Timeout:
        error += 1
        return None, f"[{request_id}/{request_count}] Timed out"
    except requests.exceptions.ConnectionError as e:
        error += 1
        return None, f"[{request_id}/{request_count}] Connection error: {e}"

    except requests.exceptions.HTTPError as e:
        error += 1
        status = e.response.status_code if e.response is not None else "unknown"
        return None, f"[{request_id}/{request_count}] HTTP error {status}"

    except requests.exceptions.RequestException as e:
        error += 1
        return None, f"[{request_id}/{request_count}] Request failed: {e}"


print(f"Sequential outputs: ")
sequence_time_start = time.perf_counter()
for i in range(request_count):
    latency, count = get_api_response(i)
    print(f"Latency of {count+1}: {int(round(latency*1000,3))} ms")
    sequence_time_end = time.perf_counter()
    if not latencies:
        print("No successful requests completed.")
        raise SystemExit(1)
print(latencies)
print(f"Max: {int(max(latencies) * 1000)} ms")
print(f"Min: {int(min(latencies) * 1000)} ms")
print(f"Average latency: {int(round((sum(latencies))/len(latencies),3) * 1000)} ms")
print(f"p50: {int(round(np.percentile(latencies,50),3) * 1000)} ms")
print(f"p95: {int(round(np.percentile(latencies,95),3) * 1000)} ms")
print(f"p99: {int(round(np.percentile(latencies,99),3) * 1000)} ms")
print(
    f"Sequential throughput: {round((request_count-error)/(sequence_time_end-sequence_time_start),3)} requests/seconds"
)

latencies = []
error = 0

print()
print(f"Concurrent outputs: ")
benchmark_start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [
        executor.submit(get_api_response, count) for count in range(request_count)
    ]
    for future in as_completed(futures):
        latency, count = future.result()
        print(f"Latency of {count+1}: {int(round(latency*1000,3))} ms")

benchmark_end = time.perf_counter()


print(latencies)
print(f"Max: {int(max(latencies) * 1000)} ms")
print(f"Min: {int(min(latencies) * 1000)} ms")
print(f"Average latency: {int(round((sum(latencies))/len(latencies),3) * 1000)} ms")
print(f"p50: {int(round(np.percentile(latencies,50),3) * 1000)} ms")
print(f"p95: {int(round(np.percentile(latencies,95),3) * 1000)} ms")
print(f"p99: {int(round(np.percentile(latencies,99),3) * 1000)} ms")
print(
    f"Concurrent throughput: {round((request_count-error)/(benchmark_end-benchmark_start),3)} requests/seconds"
)


# https://abhi-api.vercel.app/api/game/dare?ref=freepublicapis.com
# https://httpbin.org/get
#  py API_latency_logger_cli.py
