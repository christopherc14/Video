import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration settings for the Educational Video Pipeline"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = "o4-mini"
    
    # Anthropic Configuration
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    ANTHROPIC_MODEL = "claude-sonnet-4-20250514"
    
    # ✅ Gemini Configuration (added)
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = "gemini-2.5-pro"
    
    # Output Directories
    OUTPUT_DIR = "output"
    AUDIO_DIR = os.path.join(OUTPUT_DIR, "audio")
    VIDEO_DIR = os.path.join(OUTPUT_DIR, "video")
    JSON_DIR = os.path.join(OUTPUT_DIR, "json")
    
    # File Paths
    LESSON_PLAN_FILE = os.path.join(JSON_DIR, "1_lesson_plan.json")
    AUDIO_PLAN_FILE = os.path.join(JSON_DIR, "2_audio_plan.json")
    ANIMATION_PLAN_FILE = os.path.join(JSON_DIR, "3_animation_plan.json")
    FINAL_VIDEO_FILE = os.path.join(OUTPUT_DIR, "final_video.mp4")
    FINAL_SUBTITLE_FILE = os.path.join(OUTPUT_DIR, "final_video.srt")
    
    # TTS Configuration (for future use)
    TTS_SERVICE = "openai"  # or "aws_polly"
    
    # Validation
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        if not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required")
        if not cls.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        return True

# Create singleton instance
config = Config()
