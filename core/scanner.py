import os
from pathlib import Path
import scandir

def scan_directory(root_path, allowed_extensions=None):
    """
    Scans directory and returns list of files.
    Skips system and inaccessible files safely.
    """
    files = []

    try:
        for entry in scandir.scandir(root_path):
            try:
                if entry.is_file(follow_symlinks=False):
                    if allowed_extensions:
                        if entry.name.lower().endswith(allowed_extensions):
                            files.append(entry.path)
                    else:
                        files.append(entry.path)

                elif entry.is_dir(follow_symlinks=False):
                    files.extend(scan_directory(entry.path, allowed_extensions))

            except (PermissionError, OSError):
                continue

    except (PermissionError, FileNotFoundError):
        pass

    return files
