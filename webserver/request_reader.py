def read_request(client_socket):
    buffer = b""

    # First, receive data until we have the headers
    while b"\r\n\r\n" not in buffer:
        data = client_socket.recv(4096)

        if not data:
            break

        buffer += data

    # Separate headers from body
    header_data, body = buffer.split(b"\r\n\r\n", 1)

    # Decode only the headers
    headers_text = header_data.decode("utf-8")

    content_length = 0

    for line in headers_text.split("\r\n"):
        if line.lower().startswith("content-length:"):
            content_length = int(line.split(":", 1)[1].strip())
            break

    # Keep receiving until the entire body arrives
    while len(body) < content_length:
        data = client_socket.recv(4096)

        if not data:
            break

        body += data

    return header_data + b"\r\n\r\n" + body