# File: modules/utils.py
import logging
import os
import shutil

def move_file(source_path: str, dest_dir: str):
    """Moves a file to a destination directory, handling potential errors."""
    try:
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
        shutil.move(source_path, os.path.join(dest_dir, os.path.basename(source_path)))
        logging.info(f"Moved {source_path} to {dest_dir}")
    except Exception as e:
        logging.error(f"Failed to move {source_path}: {e}")
