import logging
from pathlib import Path

# Used by import dags to delete files after successful import
def delete_file(file_path: Path)-> bool:
    """Delete file after successful import.
    
    Args:
        file_path (Path): Path to the file to delete
            
    Returns:
        bool: True if file was successfully deleted, False otherwise
    """
    try:
        if file_path.exists():
            file_path.unlink()
            logging.info(f"🗑️ Successfully deleted file: {file_path.name}")
            return True
        else:
            logging.warning(f"⚠️ File not found for deletion: {file_path.name}")
            return True  # Return True since there's nothing to delete
    except Exception as e:
        logging.error(f"❌ Error deleting file {file_path.name}: {str(e)}")
        return False 