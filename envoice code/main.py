# File: main.py
import os
import logging
import shutil
import argparse
from dotenv import load_dotenv
from modules.pdf_parser import extract_text_from_pdf
from modules.gpt_extract import extract_and_classify_text
from modules.excel_writer import append_to_excel
from modules.drive_upload import upload_to_drive
from modules.utils import move_file

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("process.log"),
        logging.StreamHandler()
    ]
)

# Configuration
PROCESSED_DIR = "processed/"
EXCEL_FILE = "excel/receipts.xlsx"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_DRIVE_CREDENTIALS_PATH = os.getenv("GOOGLE_DRIVE_CREDENTIALS_PATH")

def process_pdf(pdf_path: str, processed_data: list):
    """Processes a single PDF file."""
    logging.info(f"Processing {pdf_path}...")

    # 1. Extract text from PDF
    text = extract_text_from_pdf(pdf_path)
    if not text:
        return

    # 2. Extract and classify data using GPT
    if OPENAI_API_KEY:
        extracted_data = extract_and_classify_text(text, OPENAI_API_KEY)
        if not extracted_data:
            return
    else:
        # Fallback logic if no API key is provided
        extracted_data = {"text": text}

    # 3. Upload to Google Drive
    if GOOGLE_DRIVE_CREDENTIALS_PATH:
        drive_link = upload_to_drive(pdf_path, GOOGLE_DRIVE_CREDENTIALS_PATH)
        if drive_link:
            extracted_data['drive_link'] = drive_link
    
    processed_data.append(extracted_data)

    # 4. Move processed file
    move_file(pdf_path, PROCESSED_DIR)

def main():
    """Main function to orchestrate the PDF processing workflow."""
    parser = argparse.ArgumentParser(description="Process PDF invoices and receipts.")
    parser.add_argument("source_dir", help="The directory to scan for PDF files.")
    args = parser.parse_args()

    logging.info(f"Starting PDF processing for directory: {args.source_dir}")

    processed_data = []
    for root, _, files in os.walk(args.source_dir):
        for filename in files:
            if filename.lower().endswith('.pdf'):
                pdf_path = os.path.join(root, filename)
                process_pdf(pdf_path, processed_data)

    if processed_data:
        append_to_excel(processed_data, EXCEL_FILE)
        logging.info(f"Successfully processed {len(processed_data)} files and updated {EXCEL_FILE}")

    logging.info("PDF processing finished.")

if __name__ == "__main__":
    main()
