# File: modules/excel_writer.py
import pandas as pd
import logging
from typing import List, Dict, Any

def append_to_excel(data: List[Dict[str, Any]], excel_path: str):
    """
    Appends new rows of data to the specified Excel file.

    Args:
        data: A list of dictionaries containing the data to append.
        excel_path: The path to the Excel file.
    """
    if not data:
        return

    df = pd.DataFrame(data)

    try:
        with pd.ExcelWriter(excel_path, mode='a', engine='openpyxl', if_sheet_exists='overlay') as writer:
            df.to_excel(writer, index=False, header=False, startrow=writer.sheets['Sheet1'].max_row)

    except FileNotFoundError:
        # If the file doesn't exist, create it with a header
        df.to_excel(excel_path, index=False)
    except Exception as e:
        logging.error(f"Failed to write to Excel file {excel_path}: {e}")