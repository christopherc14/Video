import os
import glob
from moviepy import VideoFileClip, AudioFileClip, concatenate_videoclips
from config import config
from utils import load_json, print_status, validate_environment

def find_rendered_video_files(animation_plan: dict) -> list:
    """
    Find the actual rendered video files from Manim output
    
    Args:
        animation_plan (dict): The animation plan from Stage 3
        
    Returns:
        list: List of tuples (scene_number, video_path, audio_path)
    """
    video_audio_pairs = []
    
    for scene in animation_plan['scenes']:
        scene_num = scene['scene_number']
        audio_path = scene['voice_file_path']
        
        # Find the actual rendered video file
        # Manim saves videos in: media/videos/scene_X/1080p60/scene_X.mp4
        video_pattern = f"media/videos/scene_{scene_num}/1080p60/scene_{scene_num}.mp4"
        
        if os.path.exists(video_pattern):
            video_path = video_pattern
        else:
            # Fallback: try to find any mp4 in the scene directory
            fallback_pattern = f"media/videos/scene_{scene_num}/1080p60/*.mp4"
            fallback_files = glob.glob(fallback_pattern)
            if fallback_files:
                video_path = fallback_files[0]  # Take the first one
            else:
                raise FileNotFoundError(f"No video file found for scene {scene_num}")
        
        # Verify audio file exists
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        video_audio_pairs.append((scene_num, video_path, audio_path))
        print_status(f"✓ Found scene {scene_num}: {video_path} + {audio_path}", "STAGE4")
    
    return video_audio_pairs

def create_synchronized_clips(video_audio_pairs: list) -> list:
    """
    Create synchronized clips by combining video and audio for each scene
    
    Args:
        video_audio_pairs (list): List of (scene_number, video_path, audio_path)
        
    Returns:
        list: List of synchronized VideoFileClip objects
    """
    synchronized_clips = []
    
    print_status("Creating synchronized clips for each scene...", "STAGE4")
    
    for scene_num, video_path, audio_path in video_audio_pairs:
        try:
            print_status(f"🎬 Processing scene {scene_num}...", "STAGE4")
            
            # Load video and audio
            video_clip = VideoFileClip(video_path)
            audio_clip = AudioFileClip(audio_path)
            
            # Set the audio to the video clip
            synced_clip = video_clip.with_audio(audio_clip)
            
            # Adjust video duration to match audio duration for perfect sync
            if video_clip.duration != audio_clip.duration:
                print_status(f"⚠ Scene {scene_num}: Video duration ({video_clip.duration:.2f}s) != Audio duration ({audio_clip.duration:.2f}s)", "STAGE4")
                # Use audio duration as the master timing
                synced_clip = synced_clip.with_duration(audio_clip.duration)
            
            synchronized_clips.append(synced_clip)
            print_status(f"✓ Scene {scene_num} synchronized (duration: {synced_clip.duration:.2f}s)", "STAGE4")
            
        except Exception as e:
            print_status(f"✗ Error processing scene {scene_num}: {e}", "ERROR")
            raise
    
    return synchronized_clips

def concatenate_final_video(synchronized_clips: list, output_path: str) -> str:
    """
    Concatenate all synchronized clips into the final video
    
    Args:
        synchronized_clips (list): List of synchronized video clips
        output_path (str): Path where final video should be saved
        
    Returns:
        str: Path to the final video file
    """
    print_status("🎥 Concatenating all scenes into final video...", "STAGE4")
    
    try:
        # Concatenate all clips in order
        final_video = concatenate_videoclips(synchronized_clips, method="compose")
        
        # Write the final video file
        print_status(f"💾 Writing final video to: {output_path}", "STAGE4")
        final_video.write_videofile(
            output_path,
            codec='libx264',
            audio_codec='aac',
            temp_audiofile='temp-audio.m4a',
            remove_temp=True,
            preset='ultrafast',  # Much faster encoding
            fps=24,  # Reduce from 60fps to 24fps for smaller size
            logger=None  # Suppress verbose output
        )
        
        # Get final video stats
        duration = final_video.duration
        print_status(f"✓ Final video created successfully!", "STAGE4")
        print_status(f"  Duration: {duration:.2f} seconds", "STAGE4")
        print_status(f"  Size: {os.path.getsize(output_path) / (1024*1024):.2f} MB", "STAGE4")
        print_status(f"  Path: {output_path}", "STAGE4")
        
        # Clean up clips to free memory
        final_video.close()
        for clip in synchronized_clips:
            clip.close()
        
        return output_path
        
    except Exception as e:
        print_status(f"✗ Error creating final video: {e}", "ERROR")
        raise

def main():
    """Main function for Stage 4 - Post-Production & Assembly"""
    if not validate_environment():
        return
    
    try:
        print_status("Starting Stage 4: Post-Production & Assembly", "STAGE4")
        
        # Load animation plan from Stage 3
        if not os.path.exists(config.ANIMATION_PLAN_FILE):
            print_status("✗ Animation plan file not found. Run Stage 3 first.", "ERROR")
            return
        
        animation_plan = load_json(config.ANIMATION_PLAN_FILE)
        
        print_status(f"Processing video: {animation_plan['video_title']}", "STAGE4")
        print_status(f"Total scenes: {len(animation_plan['scenes'])}", "STAGE4")
        
        # Step 1: Find all rendered video and audio files
        video_audio_pairs = find_rendered_video_files(animation_plan)
        
        # Step 2: Create synchronized clips (video + audio for each scene)
        synchronized_clips = create_synchronized_clips(video_audio_pairs)
        
        # Step 3: Concatenate into final video
        final_video_path = concatenate_final_video(synchronized_clips, config.FINAL_VIDEO_FILE)
        
        print_status("Stage 4 completed successfully!", "STAGE4")
        print_status(f"🎉 Final video ready: {final_video_path}", "STAGE4")
        
    except Exception as e:
        print_status(f"Stage 4 failed: {e}", "ERROR")

if __name__ == "__main__":
    main() 