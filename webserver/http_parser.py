class HTTPRequest:
    def __init__(self, method, path, version, headers, body):
        self.method = method
        self.path = path
        self.version = version
        self.headers = headers
        self.body = body


def parse_request(request_data):
    request_text = request_data.decode("utf-8")

    header_part, body = request_text.split("\r\n\r\n", 1)

    lines = request_text.split("\r\n")

    request_line = lines[0]

    parts = request_line.split(" ")

    method = parts[0]
    path = parts[1]
    version = parts[2]

    headers = {}

    for line in lines[1:]:
        if ":" in line:
            key, value = line.split(":", 1)

            headers[key.strip()] = value.strip()

    return HTTPRequest(
        method,
        path,
        version,
        headers,
        body
    )