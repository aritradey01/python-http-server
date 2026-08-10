import json

from urllib.parse import parse_qs
from urllib.parse import urlparse

from webserver.static_files import get_static_file
from webserver.response import json_response, error_response


users = []

next_user_id = 1


def route_request(request):

    global next_user_id

    # -------------------------------------------------
    # 405 - Method Not Allowed
    # -------------------------------------------------

    if request.method not in ["GET", "POST", "PUT", "DELETE"]:
        return (
            "HTTP/1.1 405 Method Not Allowed",
            "text/html",
            "<h1>405 - Method Not Allowed</h1>"
        )

    # -------------------------------------------------
    # GET /search?q=...
    # -------------------------------------------------

    if request.path.startswith("/search"):

        parsed_url = urlparse(request.path)

        query_params = parse_qs(parsed_url.query)

        search_term = query_params.get("q", [""])[0]

        return (
            "HTTP/1.1 200 OK",
            "text/html",
            f"<h1>You searched for: {search_term}</h1>"
        )

    # -------------------------------------------------
    # DELETE /users/:id
    # -------------------------------------------------

    if request.method == "DELETE" and request.path.startswith("/users/"):

        user_id_text = request.path.split("/")[-1]

        try:
            user_id = int(user_id_text)

        except ValueError:
            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Invalid user ID"
            )

        for index, user in enumerate(users):

            if user["id"] == user_id:

                users.pop(index)

                return json_response(
                    "HTTP/1.1 200 OK",
                    {
                        "message": "User deleted"
                    }
                )

        return error_response(
            "HTTP/1.1 404 Not Found",
            "User not found"
        )

    # -------------------------------------------------
    # GET /users/:id
    # -------------------------------------------------

    if request.method == "GET" and request.path.startswith("/users/"):

        user_id_text = request.path.split("/")[-1]

        try:
            user_id = int(user_id_text)

        except ValueError:
            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Invalid user ID"
            )

        for user in users:

            if user["id"] == user_id:

                return json_response(
                    "HTTP/1.1 200 OK",
                    user
                )

        return error_response(
            "HTTP/1.1 404 Not Found",
            "User not found"
        )

    # -------------------------------------------------
    # PUT /users/:id
    # -------------------------------------------------

    if request.method == "PUT" and request.path.startswith("/users/"):

        user_id_text = request.path.split("/")[-1]

        try:
            user_id = int(user_id_text)

        except ValueError:
            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Invalid user ID"
            )

        content_type = request.headers.get(
            "Content-Type",
            ""
        )

        if "application/json" not in content_type:

            return error_response(
                "HTTP/1.1 415 Unsupported Media Type",
                "Expected application/json"
            )

        try:
            data = json.loads(request.body)

        except json.JSONDecodeError:

            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Invalid JSON"
            )

        name = data.get("name")

        if not name:

            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Name is required"
            )

        for user in users:

            if user["id"] == user_id:

                user["name"] = name

                return json_response(
                    "HTTP/1.1 200 OK",
                    user
                )

        return error_response(
            "HTTP/1.1 404 Not Found",
            "User not found"
        )

    # -------------------------------------------------
    # GET /users
    # -------------------------------------------------

    if request.method == "GET" and request.path == "/users":

        return json_response(
            "HTTP/1.1 200 OK",
            users
        )

    # -------------------------------------------------
    # POST /users
    # -------------------------------------------------

    if request.method == "POST" and request.path == "/users":

        content_type = request.headers.get(
            "Content-Type",
            ""
        )

        if "application/json" not in content_type:

            return error_response(
                "HTTP/1.1 415 Unsupported Media Type",
                "Expected application/json"
            )

        try:
            data = json.loads(request.body)

        except json.JSONDecodeError:

            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Invalid JSON"
            )

        name = data.get("name")

        if not name:

            return error_response(
                "HTTP/1.1 400 Bad Request",
                "Name is required"
            )

        user = {
            "id": next_user_id,
            "name": name
        }

        users.append(user)

        next_user_id += 1

        return json_response(
            "HTTP/1.1 201 Created",
            user
        )

    # -------------------------------------------------
    # POST /submit
    # -------------------------------------------------

    if request.method == "POST" and request.path == "/submit":

        form_data = parse_qs(request.body)

        name = form_data.get(
            "name",
            [""]
        )[0]

        return (
            "HTTP/1.1 200 OK",
            "text/html",
            f"<h1>Hello, {name}!</h1>"
        )

    # -------------------------------------------------
    # GET /about
    # -------------------------------------------------

    if request.method == "GET" and request.path == "/about":

        return (
            "HTTP/1.1 200 OK",
            "text/html",
            "<h1>About My Python Web Server</h1>"
        )

    # -------------------------------------------------
    # GET /
    # -------------------------------------------------

    if request.method == "GET" and request.path == "/":

        result = get_static_file("/index.html")

        if result:

            body, content_type = result

            return (
                "HTTP/1.1 200 OK",
                content_type,
                body
            )

    # -------------------------------------------------
    # Static files
    # -------------------------------------------------

    if request.method == "GET":

        result = get_static_file(request.path)

        if result:

            body, content_type = result

            return (
                "HTTP/1.1 200 OK",
                content_type,
                body
            )

    # -------------------------------------------------
    # 404 - Page Not Found
    # -------------------------------------------------

    return (
        "HTTP/1.1 404 Not Found",
        "text/html",
        "<h1>404 - Page Not Found</h1>"
    )