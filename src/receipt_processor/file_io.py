# file_io.py
"""File input/output utilities for receipt processing.

This module provides functions for reading files from disk and encoding
them as base64 strings for transmission to the language model API.
"""

import os
import base64


def encode_file(path):
    """Encode a file as a base64 string.
    
    Reads a file in binary mode and converts its contents to a base64-encoded
    UTF-8 string suitable for transmission in API requests.
    
    Args:
        path (str): Path to the file to be encoded.
    
    Returns:
        str: Base64-encoded representation of the file contents.
    
    Raises:
        FileNotFoundError: If the specified file does not exist.
        IOError: If the file cannot be read.
    
    Example:
        >>> encoded = encode_file("receipt.jpg")
        >>> print(encoded[:20])
        '/9j/4AAQSkZJRgABAQEA'
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def list_files(dirpath):
    """List all files in a directory.
    
    Iterates through a directory and yields the name and full path of each
    file found. Subdirectories are not traversed.
    
    Args:
        dirpath (str): Path to the directory to scan.
    
    Yields:
        tuple: A tuple containing (filename, full_path) for each file.
    
    Raises:
        FileNotFoundError: If the directory does not exist.
        PermissionError: If the directory cannot be accessed.
    
    Example:
        >>> for name, path in list_files("./receipts"):
        ...     print(f"Found: {name} at {path}")
        Found: receipt1.jpg at ./receipts/receipt1.jpg
        Found: receipt2.png at ./receipts/receipt2.png
    """
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path