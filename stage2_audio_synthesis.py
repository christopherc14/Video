import json
import os
from pathlib import Path
from openai import OpenAI
from config import config
from utils import load_json, save_json, print_status, validate_environment

def wrap_narration_in_ssml(narration: str) -> str:
    """
    Wrap narration text in basic SSML tags for TTS processing
    Using Method 1 (Simple & Reliable) from PLAN.md
    
    Args:
        narration (str): The original narration text
        
    Returns:
        str: SSML-wrapped narration
    """
    return f"<speak>{narration}</speak>"

def generate_audio_from_text(text: str, output_path: str) -> str:
    """
    Generate audio file from text using OpenAI TTS
    
    Args:
        text (str): The text to convert to speech
        output_path (str): Path where audio file should be saved
        
    Returns:
        str: Path to the generated audio file
    """
    try:
        client = OpenAI(api_key=config.OPENAI_API_KEY)
        
        # Ensure output directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Generate speech using latest OpenAI TTS model
        response = client.audio.speech.create(
            model="gpt-4o-mini-tts",  # Latest TTS model
            voice="coral",  # Optimized for educational content with cheerful tone
            input=text,
            instructions="Speak in a clear, educational tone suitable for learning. Speak slowly, so the user understand like you are explaining."
        )
        
        # Save audio file using streaming response
        response.stream_to_file(output_path)
        print_status(f"✓ Audio generated: {output_path}", "STAGE2")
        return output_path
        
    except Exception as e:
        print_status(f"✗ Error generating audio: {e}", "ERROR")
        raise

def process_lesson_plan_for_audio(lesson_plan: dict) -> dict:
    """
    Process lesson plan to add SSML scripts and generate audio files
    
    Args:
        lesson_plan (dict): The lesson plan from Stage 1
        
    Returns:
        dict: Updated lesson plan with audio information
    """
    print_status("Processing lesson plan for audio synthesis", "STAGE2")
    
    # Create a copy to avoid modifying original
    audio_plan = lesson_plan.copy()
    
    for scene in audio_plan['scenes']:
        scene_num = scene['scene_number']
        narration = scene['narration']
        
        # Wrap in SSML (Method 1 from PLAN.md)
        ssml_script = wrap_narration_in_ssml(narration)
        
        # Define audio file path
        audio_filename = f"scene_{scene_num}.mp3"
        audio_path = os.path.join(config.AUDIO_DIR, audio_filename)
        
        # Generate audio file
        voice_file_path = generate_audio_from_text(narration, audio_path)
        
        # Add new fields to scene
        scene['ssml_script'] = ssml_script
        scene['voice_file_path'] = voice_file_path
        
        print_status(f"✓ Processed scene {scene_num}", "STAGE2")
    
    return audio_plan

def save_audio_plan(audio_plan: dict) -> str:
    """
    Save the audio plan to the designated JSON file
    
    Args:
        audio_plan (dict): The audio plan data
        
    Returns:
        str: The filepath where the audio plan was saved
    """
    filepath = config.AUDIO_PLAN_FILE
    save_json(audio_plan, filepath)
    print_status(f"✓ Audio plan saved to: {filepath}", "STAGE2")
    return filepath

def main():
    """Main function for Stage 2 - Audio Synthesis Agent"""
    if not validate_environment():
        return
    
    try:
        print_status("Starting Stage 2: Audio Synthesis Agent", "STAGE2")
        
        # Load lesson plan from Stage 1
        if not os.path.exists(config.LESSON_PLAN_FILE):
            print_status("✗ Lesson plan file not found. Run Stage 1 first.", "ERROR")
            return
        
        lesson_plan = load_json(config.LESSON_PLAN_FILE)
        
        # Process for audio
        audio_plan = process_lesson_plan_for_audio(lesson_plan)
        
        # Display summary
        print_status("Audio synthesis completed:", "STAGE2")
        print(f"  Title: {audio_plan['video_title']}")
        print(f"  Scenes processed: {len(audio_plan['scenes'])}")
        print(f"  Audio files generated in: {config.AUDIO_DIR}")
        
        # Save audio plan
        save_audio_plan(audio_plan)
        
        print_status("Stage 2 completed successfully!", "STAGE2")
        
    except Exception as e:
        print_status(f"Stage 2 failed: {e}", "ERROR")

if __name__ == "__main__":
    main() 