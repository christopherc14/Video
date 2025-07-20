import os
import json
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