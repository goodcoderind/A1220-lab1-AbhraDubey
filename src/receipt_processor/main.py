# main.py
"""Main module for receipt processing application.

This module provides the command-line interface for processing receipt images
and extracting structured information from them using a language model.
"""

import json
import argparse
from . import file_io as io_mod
from . import gpt


def process_directory(dirpath):
    """Process all receipt images in a directory and extract information.
    
    Iterates through all files in the specified directory, encodes each image,
    and uses a language model to extract receipt information including date,
    amount, vendor, and category.
    
    Args:
        dirpath (str): Path to the directory containing receipt image files.
    
    Returns:
        dict: A dictionary mapping filenames to their extracted receipt data.
            Each value is a dictionary containing 'date', 'amount', 'vendor',
            and 'category' fields.
    
    Example:
        >>> results = process_directory("./receipts")
        >>> print(results["receipt1.jpg"])
        {'date': '2024-01-15', 'amount': '42.50', 'vendor': 'Coffee Shop', 
         'category': 'Meals'}
    """
    results = {}
    for name, path in io_mod.list_files(dirpath):
        image_b64 = io_mod.encode_file(path)
        data = gpt.extract_receipt_info(image_b64)
        results[name] = data
    return results


def main():
    """Execute the main command-line interface for receipt processing.
    
    Parses command-line arguments, processes the specified directory of
    receipt images, and optionally prints the results as JSON.
    
    Command-line Arguments:
        dirpath: Path to directory containing receipt images (required).
        --print: If specified, prints the extracted data as formatted JSON.
    
    Example:
        $ python main.py receipts --print
    """
    parser = argparse.ArgumentParser(
        description="Extract information from receipt images using AI"
    )
    parser.add_argument("dirpath", help="Directory containing receipt images")
    parser.add_argument("--print", action="store_true", 
                       help="Print extracted data as JSON")
    args = parser.parse_args()

    data = process_directory(args.dirpath)
    if args.print:
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()