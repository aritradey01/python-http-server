import time
import urllib.request

URL = "http://127.0.0.1:8080/"
REQUESTS = 100


def run_benchmark():

    successful = 0

    start_time = time.perf_counter()

    for _ in range(REQUESTS):

        try:
            with urllib.request.urlopen(URL) as response:

                if response.status == 200:
                    successful += 1

        except Exception as error:
            print("Request failed:", error)

    end_time = time.perf_counter()

    total_time = end_time - start_time

    requests_per_second = REQUESTS / total_time

    average_latency = (
        total_time / REQUESTS
    ) * 1000

    print()
    print("========== HTTP SERVER BENCHMARK ==========")
    print(f"Total requests:       {REQUESTS}")
    print(f"Successful requests:  {successful}")
    print(f"Total time:            {total_time:.4f} seconds")
    print(f"Average latency:       {average_latency:.2f} ms")
    print(f"Requests per second:   {requests_per_second:.2f}")
    print("===========================================")


if __name__ == "__main__":
    run_benchmark()