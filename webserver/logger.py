from datetime import datetime
import threading


def log_request(client_address, method, path, status):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    thread_name = threading.current_thread().name

    print(
        f"{timestamp} | "
        f"{client_address[0]} | "
        f"{thread_name} | "
        f"{method} | "
        f"{path} | "
        f"{status}"
    )