# gpt.py
"""Language model integration for receipt information extraction.

This module handles communication with OpenAI's API to extract structured
information from receipt images using vision-capable language models.
"""

import json
from openai import OpenAI

client = OpenAI()

CATEGORIES = ["Meals", "Transport", "Lodging", "Office Supplies", 
              "Entertainment", "Other"]


def extract_receipt_info(image_b64):
    """Extract structured information from a receipt image using GPT-4 Vision.
    
    Sends a base64-encoded receipt image to OpenAI's GPT-4 model with vision
    capabilities and extracts key information including the date, total amount,
    vendor name, and expense category.
    
    Args:
        image_b64 (str): Base64-encoded string representation of the receipt
            image in JPEG format.
    
    Returns:
        dict: A dictionary containing the extracted receipt information with
            the following keys:
            - date (str or None): Receipt date as a string.
            - amount (str or None): Total amount paid as shown on receipt.
            - vendor (str or None): Name of the merchant or vendor.
            - category (str or None): Expense category from predefined list.
    
    Raises:
        openai.OpenAIError: If the API request fails.
        json.JSONDecodeError: If the model response is not valid JSON.
    
    Note:
        The function uses a deterministic seed (43) for reproducible results.
        Fields that cannot be determined are set to null in the response.
    
    Example:
        >>> image_data = encode_file("receipt.jpg")
        >>> info = extract_receipt_info(image_data)
        >>> print(info)
        {'date': '2024-01-15', 'amount': '$42.50', 'vendor': 'Starbucks',
         'category': 'Meals'}
    """
    prompt = f"""
You are an information extraction system.
Extract ONLY the following fields from the receipt image:

date: the receipt date as a string
amount: the total amount paid as it appears on the receipt
vendor: the merchant or vendor name
category: one of [{", ".join(CATEGORIES)}]

Return EXACTLY one JSON object with these four keys and NOTHING ELSE.
Do not include explanations, comments, or formatting.
Do not wrap the JSON in markdown.
If a field cannot be determined, use null.

The output must be valid JSON.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        seed=43,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        }
                    }
                ]
            }
        ]
    )
    return json.loads(response.choices[0].message.content)