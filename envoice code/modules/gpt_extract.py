# File: modules/gpt_extract.py
from openai import OpenAI
import json
import logging
import time
from typing import Dict, Any

def extract_and_classify_text(text: str, api_key: str) -> Dict[str, Any] | None:
    """
    Uses OpenAI's GPT-4 to extract structured data from text and classify it.

    Args:
        text: The text to process.
        api_key: Your OpenAI API key.

    Returns:
        A dictionary with the extracted data, or None if parsing fails.
    """
    client = OpenAI(api_key=api_key)
    prompt = f"""
    Extract the following fields from the invoice or receipt text below and return a JSON object.
    - date (in YYYY-MM-DD format)
    - supplier_name
    - invoice_number
    - total_amount (as a float)
    - amount_before_vat (as a float)
    - vat_amount (as a float)
    - transaction_type ("Income" or "Expense")

    Text:
    {text}

    JSON output:
    """

    for attempt in range(3):
        try:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert data extraction assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0,
            )
            
            # Correctly access the response content
            if response.choices and response.choices[0].message:
                content = response.choices[0].message.content
                # Clean the content to ensure it's valid JSON
                # The model sometimes returns JSON wrapped in ```json ... ```
                if content.startswith("```json"):
                    content = content[7:-4].strip()
                
                return json.loads(content)
            else:
                logging.error("Received an empty or invalid response from OpenAI API.")
                return None

        except json.JSONDecodeError as e:
            logging.error(f"Failed to parse JSON on attempt {attempt + 1}: {e}")
            time.sleep(2)  # Wait before retrying
        except Exception as e:
            logging.error(f"API call failed on attempt {attempt + 1}: {e}")
            time.sleep(2)

    logging.error("Failed to extract data after 3 attempts.")
    return None
