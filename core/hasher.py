import hashlib

def get_file_hash(file_path, chunk_size=8192):
    """
    Generates MD5 hash for a file.
    Reads file in chunks (safe for large files).
    """
    hasher = hashlib.md5()

    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                hasher.update(chunk)
        return hasher.hexdigest()

    except (PermissionError, OSError):
        return None
