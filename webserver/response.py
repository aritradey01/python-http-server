import json


def json_response(status, data):
    return (
        status,
        "application/json",
        json.dumps(data)
    )


def error_response(status, message):
    return json_response(
        status,
        {
            "error": message
        }
    )


class HTTPResponse:

    def __init__(self, status, content_type, body):
        self.status = status
        self.content_type = content_type
        self.body = body

    def to_bytes(self):

        if isinstance(self.body, str):
            body = self.body.encode("utf-8")
        else:
            body = self.body

        content_length = len(body)

        headers = (
            f"{self.status}\r\n"
            f"Content-Type: {self.content_type}\r\n"
            f"Content-Length: {content_length}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode("utf-8")

        return headers + body