import json
import os
import subprocess
from typing import Dict, Any, Optional
import anthropic
from anthropic import Anthropic
from anthropic.types import Message
from config import config
from utils import load_json, save_json, print_status, validate_environment

# Schema adapted from PLAN.md for Claude tool-calling
MANIM_CODE_SCHEMA = {
    "type": "object",
    "properties": {
        "manim_code": {
            "type": "string",
            "description": "The complete, runnable Python code for a single Manim scene. Should be clean Python code without markdown backticks. Very very strcitly.",
            "minLength": 25
        }
    },
    "required": ["manim_code"],
    "additionalProperties": False
}

class ClaudeManímCodeGenerator:
    """
    Claude-based Manim code generator using structured outputs with tool-calling mechanism.
    Claude is better at generating Manim code than OpenAI models.
    """
    
    def __init__(self):
        """Initialize Claude client using config"""
        self.client = Anthropic(api_key=config.ANTHROPIC_API_KEY)
        
        # Create tool schema for Manim code generation
        self.manim_tool = {
            "name": "generate_manim_code",
            "description": "Generate complete, runnable Manim Python code for educational animations based on narration and visual suggestions.",
            "input_schema": MANIM_CODE_SCHEMA
        }

    def generate_manim_code(self, scene_data: dict) -> str:
        """
        Generate Manim code for a single scene using Claude with structured outputs
        
        Args:
            scene_data (dict): Scene data containing narration and visual_suggestion
            
        Returns:
            str: The generated Manim Python code
        """
        scene_num = scene_data['scene_number']
        narration = scene_data['narration']
        visual_suggestion = scene_data['visual_suggestion']
        
        print_status(f"Generating Manim code for scene {scene_num} using Claude", "STAGE3")
        
        try:
            # Create detailed prompt for Claude
            user_prompt = f"""You are an expert Manim developer. Create a complete, self-contained Python script for Scene{scene_num}.

REQUIREMENTS:
- Class name must be Scene{scene_num}
- Use proper Manim imports (from manim import *)
- Animation should match the visual suggestion exactly
- Time the animation to roughly match narration length (~{len(narration.split()) * 0.5} seconds)
- Use ONLY standard Manim colors: RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE, PINK, WHITE, BLACK, GRAY
- Include proper wait times and smooth transitions
- Use Rectangle, Circle, Text, Arrow objects for educational visuals
- Ensure all color constants are properly defined in Manim
- Be very very carefull, and avoid any case of overlaping of shapes, and other mistakes.

SCENE DETAILS:
Narration: {narration}
Visual Suggestion: {visual_suggestion}

CRITICAL: Only use predefined Manim color constants like RED, BLUE, GREEN, YELLOW, WHITE, etc. Do not use undefined colors like LIGHT_BLUE.

Generate clean, executable Manim code without any markdown formatting."""

            # Make API call with forced tool usage
            response = self.client.messages.create(
                model=config.ANTHROPIC_MODEL,
                max_tokens=4096,
                messages=[{"role": "user", "content": user_prompt}],
                tools=[self.manim_tool],
                tool_choice={
                    "type": "tool", 
                    "name": "generate_manim_code"
                }
            )
            
            # Extract structured data from tool use
            manim_code = self._extract_tool_result(response)
            
            print_status(f"✓ Manim code generated for scene {scene_num}", "STAGE3")
            return manim_code
            
        except Exception as e:
            print_status(f"✗ Error generating Manim code for scene {scene_num}: {e}", "ERROR")
            raise

    def _extract_tool_result(self, response: Message) -> str:
        """Extract the Manim code from Claude's tool use response"""
        # Find the tool use block in the response
        tool_use_block = None
        for content_block in response.content:
            if hasattr(content_block, 'type') and content_block.type == "tool_use":
                if content_block.name == "generate_manim_code":
                    tool_use_block = content_block
                    break
        
        if not tool_use_block:
            raise Exception("No tool use found in Claude's response")
        
        # Extract the Manim code
        extracted_data = tool_use_block.input
        
        if 'manim_code' not in extracted_data:
            raise Exception("Missing 'manim_code' in Claude's response")
        
        return extracted_data['manim_code']

# Initialize global Claude generator
claude_generator = ClaudeManímCodeGenerator()

def generate_manim_code(scene_data: dict) -> str:
    """
    Wrapper function to maintain compatibility with existing code
    """
    return claude_generator.generate_manim_code(scene_data)

def save_manim_script(scene_num: int, manim_code: str) -> str:
    """
    Save Manim code to a Python file
    
    Args:
        scene_num (int): Scene number
        manim_code (str): The Manim Python code
        
    Returns:
        str: Path to the saved script file
    """
    script_filename = f"scene_{scene_num}.py"
    script_path = os.path.join(config.VIDEO_DIR, script_filename)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(script_path), exist_ok=True)
    
    # Clean the code (remove markdown backticks if present)
    clean_code = manim_code.strip()
    if clean_code.startswith("```python"):
        clean_code = clean_code[9:]
    if clean_code.startswith("```"):
        clean_code = clean_code[3:]
    if clean_code.endswith("```"):
        clean_code = clean_code[:-3]
    
    # Save the script
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(clean_code.strip())
    
    print_status(f"✓ Manim script saved: {script_path}", "STAGE3")
    return script_path

def render_manim_scene(script_path: str, scene_num: int) -> str:
    """
    Render Manim scene to video file using virtual environment's manim
    
    Args:
        script_path (str): Path to the Manim script
        scene_num (int): Scene number
        
    Returns:
        str: Path to the rendered video file
    """
    video_filename = f"scene_{scene_num}.mp4"
    video_path = os.path.join(config.VIDEO_DIR, video_filename)
    
    try:
        print_status(f"🎬 Rendering Manim scene {scene_num}...", "STAGE3")
        
        # Use virtual environment's manim binary
        manim_binary = os.path.join(os.getcwd(), ".venv", "bin", "manim")
        
        # Render the scene with proper output settings
        result = subprocess.run([
            manim_binary, 
            script_path, 
            f"Scene{scene_num}",
            "-o", video_filename,
            "--format", "mp4",
            "-v", "WARNING"  # Reduce verbose output
        ], 
        capture_output=True,
        text=True,
        timeout=120  # 2 minute timeout per scene
        )
        
        if result.returncode == 0:
            print_status(f"✓ Scene {scene_num} rendered successfully", "STAGE3")
        else:
            print_status(f"⚠ Manim rendering had issues for scene {scene_num}", "STAGE3")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        print_status(f"⚠ Manim rendering timed out for scene {scene_num}", "STAGE3")
    except Exception as e:
        print_status(f"⚠ Manim rendering error for scene {scene_num}: {e}", "STAGE3")
    
    return video_path

def process_audio_plan_for_animation(audio_plan: dict) -> dict:
    """
    Process audio plan to add Manim code and video file paths
    
    Args:
        audio_plan (dict): The audio plan from Stage 2
        
    Returns:
        dict: Updated plan with animation information
    """
    print_status("Processing audio plan for animation generation", "STAGE3")
    
    # Create a copy to avoid modifying original
    animation_plan = audio_plan.copy()
    
    for scene in animation_plan['scenes']:
        scene_num = scene['scene_number']
        
        # Generate Manim code for this scene
        manim_code = generate_manim_code(scene)
        
        # Save the Manim script
        script_path = save_manim_script(scene_num, manim_code)
        
        # Render the scene (deferred until Manim env is setup)
        video_path = render_manim_scene(script_path, scene_num)
        
        # Add new fields to scene
        scene['manim_code'] = manim_code
        scene['video_clip_path'] = video_path
        
        print_status(f"✓ Processed animation for scene {scene_num}", "STAGE3")
    
    return animation_plan

def save_animation_plan(animation_plan: dict) -> str:
    """
    Save the animation plan to the designated JSON file
    
    Args:
        animation_plan (dict): The animation plan data
        
    Returns:
        str: The filepath where the animation plan was saved
    """
    filepath = config.ANIMATION_PLAN_FILE
    save_json(animation_plan, filepath)
    print_status(f"✓ Animation plan saved to: {filepath}", "STAGE3")
    return filepath

def main():
    """Main function for Stage 3 - Animation Generation Agent"""
    if not validate_environment():
        return
    
    try:
        print_status("Starting Stage 3: Animation Generation Agent", "STAGE3")
        
        # Load audio plan from Stage 2
        if not os.path.exists(config.AUDIO_PLAN_FILE):
            print_status("✗ Audio plan file not found. Run Stage 2 first.", "ERROR")
            return
        
        audio_plan = load_json(config.AUDIO_PLAN_FILE)
        
        # Process for animation
        animation_plan = process_audio_plan_for_animation(audio_plan)
        
        # Display summary
        print_status("Animation generation completed:", "STAGE3")
        print(f"  Title: {animation_plan['video_title']}")
        print(f"  Scenes processed: {len(animation_plan['scenes'])}")
        print(f"  Manim scripts generated in: {config.VIDEO_DIR}")
        print(f"  Note: Video rendering deferred (Manim env not setup)")
        
        # Save animation plan
        save_animation_plan(animation_plan)
        
        print_status("Stage 3 completed successfully!", "STAGE3")
        
    except Exception as e:
        print_status(f"Stage 3 failed: {e}", "ERROR")

if __name__ == "__main__":
    main() 