import os
import json
import shutil
from typing import Dict, Any
from config import config

def create_output_directories():
    """Create all necessary output directories"""
    directories = [
        config.OUTPUT_DIR,
        config.AUDIO_DIR,
        config.VIDEO_DIR,
        config.JSON_DIR
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")

def cleanup_all_generated_files():
    """Clean up all generated files and media to start fresh"""
    cleanup_paths = [
        # Output directories
        config.AUDIO_DIR,
        config.VIDEO_DIR,
        config.JSON_DIR,
        # Manim media directories
        "media/images",
        "media/texts", 
        "media/videos"
    ]
    
    print_status("🧹 Cleaning up all generated files...", "CLEANUP")
    
    for path in cleanup_paths:
        if os.path.exists(path):
            try:
                # Remove all contents but keep the directory
                for item in os.listdir(path):
                    item_path = os.path.join(path, item)
                    if os.path.isfile(item_path):
                        os.remove(item_path)
                        print(f"  ✓ Removed file: {item_path}")
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                        print(f"  ✓ Removed directory: {item_path}")
                        
                print(f"✓ Cleaned: {path}")
            except Exception as e:
                print(f"⚠ Could not clean {path}: {e}")
        else:
            print(f"⚠ Path doesn't exist: {path}")
    
    # Recreate the output directories
    create_output_directories()
    print_status("✓ Cleanup completed - ready for fresh start!", "CLEANUP")

def save_json(data: Dict[str, Any], filepath: str) -> None:
    """Save data to JSON file with proper formatting"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✓ Saved JSON: {filepath}")

def load_json(filepath: str) -> Dict[str, Any]:
    """Load data from JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(f"✓ Loaded JSON: {filepath}")
    return data

def validate_environment():
    """Validate environment setup"""
    try:
        config.validate()
        print("✓ Environment validation passed")
        return True
    except ValueError as e:
        print(f"✗ Environment validation failed: {e}")
        return False

def print_status(message: str, stage: str = "INFO"):
    """Print formatted status message"""
    print(f"[{stage}] {message}") 