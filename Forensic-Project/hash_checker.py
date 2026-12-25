import hashlib
import os


def calculate_hash(file_path):
    if not os.path.isfile(file_path):
        print("Error: File not found.")
        return None

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print("Error:", error)
        return None
