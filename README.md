# 🐍 Python Web Server From Scratch

A lightweight HTTP/1.1 web server built from scratch using Python TCP sockets — without Flask, Django, FastAPI, or any other web framework.

This project was built to understand what happens underneath a modern web framework: TCP connections, HTTP requests, headers, request bodies, routing, static files, MIME types, REST APIs, threading, logging, error handling, and graceful server shutdown.

## 🚀 Features

* TCP socket-based HTTP server
* HTTP/1.1 request parsing
* HTTP methods:

  * GET
  * POST
  * PUT
  * DELETE
* HTTP headers parsing
* Request body parsing
* URL-encoded form data
* JSON request handling
* Query parameter parsing
* Static file serving
* Automatic MIME type detection
* REST API with CRUD operations
* Multi-threaded client handling
* Request logging
* HTTP error handling
* Graceful server shutdown
* Configuration management
* Automated unit tests

## 🏗️ Architecture

```text
                    Browser / curl
                          │
                          ▼
                  ┌───────────────┐
                  │ TCP Socket    │
                  │    Server     │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ Client Thread │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ Request Reader│
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ HTTP Parser   │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │    Router     │
                  └───────┬───────┘
                          │
              ┌───────────┼───────────┐
              ▼           ▼           ▼
          Static Files   REST API   Other Routes
              │           │
              └─────┬─────┘
                    ▼
             HTTP Response
                    │
                    ▼
                 Client
```
![Python HTTP Web Server Architecture](docs/architecture.png)

## 📁 Project Structure

```text
python-web-server/
│
├── server.py
├── config.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── webserver/
│   ├── __init__.py
│   ├── http_parser.py
│   ├── request_reader.py
│   ├── response.py
│   ├── router.py
│   ├── static_files.py
│   └── logger.py
│
├── public/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── tests/
    └── test_server.py
```

## ⚙️ Requirements

* Python 3.x
* Windows, Linux, or macOS
* No external Python packages are currently required.

## ▶️ Running the Server

Clone the repository and enter the project directory:

```bash
git clone <your-repository-url>
cd python-web-server
```

Start the server:

```bash
python server.py
```

The server will start at:

```text
http://127.0.0.1:8080
```

Open the URL in your browser.

## 🧪 Running Tests

The project currently contains **16 automated tests** covering HTTP parsing, routing, REST APIs, CRUD operations, and error handling.


```text
Ran 16 tests in 0.066s

OK
```

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

Current result:

```text
Ran 16 tests

OK
```

The tests cover:

* HTTP request parsing
* Headers
* Request bodies
* Routing
* Search queries
* Static/home routes
* REST API
* CRUD operations
* Invalid JSON
* Invalid user IDs
* Missing users
* Unsupported HTTP methods
* Unsupported content types

## 🌐 API Documentation

### GET `/`

Returns the main HTML page.

```http
GET /
```

### GET `/about`

Returns the about page.

```http
GET /about
```

### GET `/search`

Supports query parameters.

Example:

```text
/search?q=python
```

### POST `/submit`

Accepts URL-encoded form data.

Example:

```text
name=Rishi
```

### POST `/users`

Creates a new user.

Request:

```http
POST /users
Content-Type: application/json
```

Body:

```json
{
  "name": "Rishi"
}
```

Response:

```json
{
  "id": 1,
  "name": "Rishi"
}
```

### GET `/users`

Returns all users.

```http
GET /users
```

Example response:

```json
[
  {
    "id": 1,
    "name": "Rishi"
  }
]
```

### GET `/users/:id`

Returns a specific user.

Example:

```http
GET /users/1
```

### PUT `/users/:id`

Updates an existing user.

Example:

```http
PUT /users/1
Content-Type: application/json
```

Body:

```json
{
  "name": "Aritra"
}
```

### DELETE `/users/:id`

Deletes a user.

Example:

```http
DELETE /users/1
```

Response:

```json
{
  "message": "User deleted"
}
```
## ⚡ Performance Benchmark

The server was benchmarked using **100 sequential HTTP requests** to the `/` endpoint.

| Metric | Result |
|---|---:|
| Total requests | 100 |
| Successful requests | 100 |
| Total time | 0.3234 seconds |
| Average latency | 3.23 ms |
| Requests per second | 309.18 |

Benchmark command:

```bash
python benchmarks/benchmark.py
```

The benchmark is intended as a basic local performance measurement and will vary depending on the machine and environment.


## ❌ HTTP Error Handling

The server handles several common HTTP errors:

| Status | Meaning                |
| ------ | ---------------------- |
| `400`  | Bad Request            |
| `404`  | Not Found              |
| `405`  | Method Not Allowed     |
| `415`  | Unsupported Media Type |

Example:

```json
{
  "error": "User not found"
}
```
## 🔌 API Examples

### Create a User

```bash
curl.exe -X POST "http://127.0.0.1:8080/users" ^
-H "Content-Type: application/json" ^
-d "{\"name\":\"Rishi\"}"

Response:

{
  "id": 1,
  "name": "Rishi"
}

Get All Users
curl.exe "http://127.0.0.1:8080/users"

Response:

[
  {
    "id": 1,
    "name": "Rishi"
  }
]

Get a User
curl.exe "http://127.0.0.1:8080/users/1"

Update a User
curl.exe -X PUT "http://127.0.0.1:8080/users/1" ^
-H "Content-Type: application/json" ^
-d "{\"name\":\"Aritra\"}"

Response:

{
  "id": 1,
  "name": "Aritra"
}

Delete a User
curl.exe -X DELETE "http://127.0.0.1:8080/users/1"

Response:

{
  "message": "User deleted"
}

## 🧵 Multi-threading

Each client connection is handled using a separate Python thread.

```text
                    Server
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
       Thread 1    Thread 2    Thread 3
          │           │           │
       Client A    Client B    Client C
```

This allows multiple clients to be served concurrently instead of forcing every client to wait for the previous request to finish.

## 📝 Request Logging

Each request is logged with information such as:

* Timestamp
* Client IP
* Thread name
* HTTP method
* Request path
* HTTP status

Example:

```text
2026-08-10 11:35:20 | 127.0.0.1 | Thread-1 | GET | / | 200
```

## 📦 MIME Type Detection

The server automatically determines the appropriate `Content-Type` based on the requested file.

Examples:

```text
.html → text/html
.css  → text/css
.js   → JavaScript
.png  → image/png
.jpg  → image/jpeg
```

Python's built-in `mimetypes` module is used for this functionality.

## 🛑 Graceful Shutdown

The server handles `Ctrl+C` using Python signal handling.

When the server receives an interrupt:

```text
Server running at http://127.0.0.1:8080
Shutting down server...
Server stopped.
```

The listening socket is closed cleanly.

## 🧠 Concepts Learned

This project helped build a practical understanding of:

* TCP/IP networking
* Client-server architecture
* Socket programming
* HTTP/1.1
* HTTP request structure
* HTTP response structure
* Headers
* Request bodies
* MIME types
* URL parsing
* REST APIs
* CRUD operations
* JSON
* Multithreading
* Error handling
* Logging
* Automated testing
* Graceful shutdown
* Modular software architecture

## 🔮 Future Improvements

Possible future improvements include:

* Thread pool instead of one thread per connection
* Persistent HTTP connections
* HTTP keep-alive
* More complete HTTP/1.1 support
* HTTPS/TLS
* Cookie and session support
* Authentication and authorization
* Database persistence
* More advanced routing
* Middleware support
* Request rate limiting
* Better performance benchmarking
* Asynchronous I/O using `asyncio`

## 📌 Project Goal

The primary goal of this project is educational: to understand how a web server works internally rather than relying entirely on high-level frameworks.

Instead of starting with:

```python
app = Flask(__name__)
```

this project starts much lower:

```python
socket.socket(...)
```

and builds the HTTP server functionality layer by layer.

## 📸 Screenshots

### Web Interface

![Python Web Server Homepage](docs/homepage.png)

## 👨‍💻 Author

**Aritra Dey**

Computer Science Undergraduate
VIT-AP

Interested in:

* Software Engineering
* Full-Stack Development
* Artificial Intelligence & Machine Learning
* Systems and Networking
