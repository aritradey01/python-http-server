import signal
import socket
import threading

from webserver.http_parser import parse_request
from webserver.router import route_request
from webserver.response import HTTPResponse
from webserver.request_reader import read_request
from webserver.logger import log_request

from config import HOST, PORT

def handle_client(client_socket, client_address):

    print(
    "Handling client in:",
    threading.current_thread().name
    )

    try:
        request_data = read_request(client_socket)

        if not request_data:
            return

        request = parse_request(request_data)

        print("Method:", request.method)
        print("Path:", request.path)
        print("Version:", request.version)
        print("Headers:", request.headers)
        print("Body:", request.body)

        status, content_type, body = route_request(request)

        log_request(
            client_address,
            request.method,
            request.path,
            status
        )

        response = HTTPResponse(
            status,
            content_type,
            body
        )

        client_socket.sendall(
            response.to_bytes()
        )

    except Exception as error:
        print("Server error:", error)

    finally:
        client_socket.close()


def start_server():

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    server_socket.settimeout(1.0)

    print(f"Server running at http://{HOST}:{PORT}")

    running = True

    def shutdown_handler(signum, frame):
        nonlocal running
        running = False
        print("\nShutting down server...")

    signal.signal(
        signal.SIGINT,
        shutdown_handler
    )

    try:

        while running:

            try:
                client_socket, client_address = server_socket.accept()

            except socket.timeout:
                continue

            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address)
            )

            client_thread.start()

    finally:

        server_socket.close()

        print("Server stopped.")

        
if __name__ == "__main__":
    start_server()