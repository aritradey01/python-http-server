import unittest

from webserver.http_parser import parse_request, HTTPRequest
from webserver.router import route_request
from webserver import router


class TestHTTPParser(unittest.TestCase):

    def test_get_request(self):

        request = (
            b"GET / HTTP/1.1\r\n"
            b"Host: 127.0.0.1:8080\r\n"
            b"User-Agent: TestClient\r\n"
            b"\r\n"
        )

        parsed = parse_request(request)

        self.assertEqual(parsed.method, "GET")
        self.assertEqual(parsed.path, "/")
        self.assertEqual(parsed.version, "HTTP/1.1")


    def test_headers(self):

        request = (
            b"GET / HTTP/1.1\r\n"
            b"Host: example.com\r\n"
            b"Connection: close\r\n"
            b"\r\n"
        )

        parsed = parse_request(request)

        self.assertEqual(
            parsed.headers["Host"],
            "example.com"
        )

        self.assertEqual(
            parsed.headers["Connection"],
            "close"
        )


    def test_request_body(self):

        request = (
            b"POST /submit HTTP/1.1\r\n"
            b"Host: 127.0.0.1:8080\r\n"
            b"Content-Type: application/x-www-form-urlencoded\r\n"
            b"Content-Length: 10\r\n"
            b"\r\n"
            b"name=Rishi"
        )

        parsed = parse_request(request)

        self.assertEqual(parsed.method, "POST")
        self.assertEqual(parsed.path, "/submit")
        self.assertEqual(parsed.body, "name=Rishi")


class TestRouter(unittest.TestCase):

    def test_home_page(self):

        request = HTTPRequest(
            "GET",
            "/",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertEqual(
            content_type,
            "text/html"
        )


    def test_not_found(self):

        request = HTTPRequest(
            "GET",
            "/does-not-exist",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 404 Not Found"
        )

        self.assertEqual(
            content_type,
            "text/html"
        )


    def test_search(self):

        request = HTTPRequest(
            "GET",
            "/search?q=python",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertIn(
            "python",
            body
        )


class TestUsersAPI(unittest.TestCase):

    def setUp(self):

        router.users.clear()
        router.next_user_id = 1


    def test_create_user(self):

        request = HTTPRequest(
            "POST",
            "/users",
            "HTTP/1.1",
            {
                "Content-Type": "application/json"
            },
            '{"name":"Rishi"}'
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 201 Created"
        )

        self.assertEqual(
            content_type,
            "application/json"
        )

        self.assertIn(
            '"name": "Rishi"',
            body
        )


    def test_get_users(self):

        router.users.append({
            "id": 1,
            "name": "Rishi"
        })

        request = HTTPRequest(
            "GET",
            "/users",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertIn(
            "Rishi",
            body
        )


    def test_get_user_by_id(self):

        router.users.append({
            "id": 1,
            "name": "Rishi"
        })

        request = HTTPRequest(
            "GET",
            "/users/1",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertIn(
            "Rishi",
            body
        )


    def test_update_user(self):

        router.users.append({
            "id": 1,
            "name": "Rishi"
        })

        request = HTTPRequest(
            "PUT",
            "/users/1",
            "HTTP/1.1",
            {
                "Content-Type": "application/json"
            },
            '{"name":"Aritra"}'
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertIn(
            "Aritra",
            body
        )


    def test_delete_user(self):

        router.users.append({
            "id": 1,
            "name": "Aritra"
        })

        request = HTTPRequest(
            "DELETE",
            "/users/1",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 200 OK"
        )

        self.assertIn(
            "User deleted",
            body
        )

        self.assertEqual(
            router.users,
            []
        )

    def test_invalid_json(self):

        request = HTTPRequest(
            "POST",
            "/users",
            "HTTP/1.1",
            {
                "Content-Type": "application/json"
            },
            '{"name":'
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 400 Bad Request"
        )

        self.assertIn(
            "Invalid JSON",
            body
        )


    def test_invalid_user_id(self):

        request = HTTPRequest(
            "GET",
            "/users/abc",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 400 Bad Request"
        )

        self.assertIn(
            "Invalid user ID",
            body
        )


    def test_user_not_found(self):

        request = HTTPRequest(
            "GET",
            "/users/999",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 404 Not Found"
        )

        self.assertIn(
            "User not found",
            body
        )


    def test_unsupported_method(self):

        request = HTTPRequest(
            "PATCH",
            "/users/1",
            "HTTP/1.1",
            {},
            ""
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 405 Method Not Allowed"
        )


    def test_wrong_content_type(self):

        request = HTTPRequest(
            "POST",
            "/users",
            "HTTP/1.1",
            {
                "Content-Type": "text/plain"
            },
            "hello"
        )

        status, content_type, body = route_request(request)

        self.assertEqual(
            status,
            "HTTP/1.1 415 Unsupported Media Type"
        )

        self.assertIn(
            "Expected application/json",
            body
        )
if __name__ == "__main__":
    unittest.main()