import os
import mimetypes


PUBLIC_DIRECTORY = os.path.abspath("public")


def get_content_type(file_path):
    content_type, _ = mimetypes.guess_type(file_path)

    if content_type is None:
        return "application/octet-stream"

    return content_type


def get_static_file(path):

    requested_path = "public" + path

    file_path = os.path.abspath(requested_path)

    # Prevent path traversal
    if not file_path.startswith(PUBLIC_DIRECTORY + os.sep):
        return None

    # Check whether file exists
    if not os.path.isfile(file_path):
        return None

    # Read file as bytes
    with open(file_path, "rb") as file:
        body = file.read()

    content_type = get_content_type(file_path)

    return body, content_type