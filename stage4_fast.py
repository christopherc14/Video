import os
import subprocess
from config import config
from utils import load_json, print_status, validate_environment

def create_ffmpeg_concat_file(animation_plan: dict) -> str:
    """
    Create FFmpeg concat file for fast video assembly
    
    Args:
        animation_plan (dict): The animation plan from Stage 3
        
    Returns:
        str: Path to the concat file
    """
    concat_file = "temp_concat.txt"
    
    with open(concat_file, 'w') as f:
        for scene in animation_plan['scenes']:
            scene_num = scene['scene_number']
            video_path = f"media/videos/scene_{scene_num}/1080p60/scene_{scene_num}.mp4"
            audio_path = f"output/audio/scene_{scene_num}.mp3"
            
            if os.path.exists(video_path) and os.path.exists(audio_path):
                # Create temporary scene with audio
                temp_scene = f"temp_scene_{scene_num}.mp4"
                
                # Use FFmpeg to quickly add audio to video
                cmd = [
                    "ffmpeg", "-y", "-loglevel", "quiet",
                    "-i", video_path,
                    "-i", audio_path,
                    "-c:v", "copy",  # Copy video without re-encoding
                    "-c:a", "aac",
                    "-shortest",  # Match shortest stream (audio)
                    temp_scene
                ]
                
                print_status(f"🎬 Processing scene {scene_num} with FFmpeg...", "STAGE4")
                result = subprocess.run(cmd, capture_output=True)
                
                if result.returncode == 0:
                    f.write(f"file '{temp_scene}'\n")
                    print_status(f"✓ Scene {scene_num} ready", "STAGE4")
                else:
                    print_status(f"✗ Failed to process scene {scene_num}", "ERROR")
                    print(result.stderr.decode())
            else:
                print_status(f"✗ Missing files for scene {scene_num}", "ERROR")
    
    return concat_file

def concatenate_with_ffmpeg(concat_file: str, output_path: str) -> str:
    """
    Use FFmpeg to quickly concatenate all scenes
    
    Args:
        concat_file (str): Path to the concat file
        output_path (str): Output video path
        
    Returns:
        str: Path to final video
    """
    print_status("🎥 Concatenating with FFmpeg (fast)...", "STAGE4")
    
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_file,
        "-c", "copy",  # Copy streams without re-encoding
        output_path
    ]
    
    result = subprocess.run(cmd, capture_output=True)
    
    if result.returncode == 0:
        print_status("✓ Final video created successfully!", "STAGE4")
        
        # Get file stats
        size_mb = os.path.getsize(output_path) / (1024*1024)
        print_status(f"  Size: {size_mb:.2f} MB", "STAGE4")
        print_status(f"  Path: {output_path}", "STAGE4")
        
        # Cleanup temp files
        cleanup_temp_files()
        
        return output_path
    else:
        print_status("✗ FFmpeg concatenation failed", "ERROR")
        print(result.stderr.decode())
        raise Exception("FFmpeg failed")

def cleanup_temp_files():
    """Remove temporary files"""
    import glob
    temp_files = glob.glob("temp_*.mp4") + glob.glob("temp_*.txt")
    for f in temp_files:
        try:
            os.remove(f)
            print_status(f"✓ Cleaned up: {f}", "STAGE4")
        except:
            pass

def main():
    """Fast Stage 4 using FFmpeg directly"""
    if not validate_environment():
        return
    
    try:
        print_status("Starting Stage 4: Fast Post-Production with FFmpeg", "STAGE4")
        
        # Load animation plan from Stage 3
        if not os.path.exists(config.ANIMATION_PLAN_FILE):
            print_status("✗ Animation plan file not found. Run Stage 3 first.", "ERROR")
            return
        
        animation_plan = load_json(config.ANIMATION_PLAN_FILE)
        
        print_status(f"Processing: {animation_plan['video_title']}", "STAGE4")
        print_status(f"Scenes: {len(animation_plan['scenes'])}", "STAGE4")
        
        # Step 1: Create concat file and process scenes
        concat_file = create_ffmpeg_concat_file(animation_plan)
        
        # Step 2: Concatenate with FFmpeg
        final_video_path = concatenate_with_ffmpeg(concat_file, config.FINAL_VIDEO_FILE)
        
        print_status("🎉 Stage 4 completed successfully!", "STAGE4")
        print_status(f"Final video: {final_video_path}", "STAGE4")
        
    except Exception as e:
        print_status(f"Stage 4 failed: {e}", "ERROR")
        cleanup_temp_files()

if __name__ == "__main__":
    main() 