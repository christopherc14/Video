import json
import openai
from config import config
from utils import save_json, print_status, validate_environment, cleanup_all_generated_files

# Initialize OpenAI client
openai.api_key = config.OPENAI_API_KEY

# Exact schema from PLAN.md
LESSON_PLAN_SCHEMA = {
    "name": "lesson_plan_schema",
    "schema": {
        "type": "object",
        "properties": {
            "video_title": {
                "type": "string",
                "description": "A concise and engaging title for the video."
            },
            "learning_objective": {
                "type": "string",
                "description": "A clear statement of what the viewer will learn."
            },
            "scenes": {
                "type": "array",
                "description": "An array of scene objects, ordered sequentially.",
                "items": {
                    "type": "object",
                    "properties": {
                        "scene_number": {
                            "type": "integer",
                            "description": "The sequential number of the scene, starting from 1."
                        },
                        "narration": {
                            "type": "string",
                            "description": "The complete narration script for this scene."
                        },
                        "visual_suggestion": {
                            "type": "string",
                            "description": "A detailed suggestion for the visual animation in this scene."
                        }
                    },
                    "required": [
                        "scene_number",
                        "narration",
                        "visual_suggestion"
                    ],
                    "additionalProperties": False
                }
            }
        },
        "required": [
            "video_title",
            "learning_objective",
            "scenes"
        ],
        "additionalProperties": False
    },
    "strict": True
}

# Exact system prompt from PLAN.md
SYSTEM_PROMPT = """You are a master educator and curriculum designer specializing in computer science. Your task is to take a complex topic and break it down into a series of simple, logical scenes for an animated video. For each scene, you must provide a clear, concise narration script and a descriptive suggestion for the visual animation.

You MUST respond with a single, valid JSON object that adheres to the provided schema. Do not add any text or explanations outside of the JSON structure. The narration should be engaging and easy for a beginner to understand."""

def generate_lesson_plan(topic: str) -> dict:
    """
    Generate a structured lesson plan for the given topic using OpenAI GPT-4.1-mini
    
    Args:
        topic (str): The educational topic to create a lesson plan for
        
    Returns:
        dict: The lesson plan following the schema from PLAN.md
    """
    print_status(f"Generating lesson plan for topic: {topic}", "STAGE1")
    
    try:
        client = openai.OpenAI(api_key=config.OPENAI_API_KEY)
        
        response = client.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"You are world's best teacher. Aim is to create online content to make the student best understand the given topic. Please do not be lazy. Create an educational video lesson plan for: {topic}"}
            ],
            response_format={"type": "json_schema", "json_schema": LESSON_PLAN_SCHEMA}
        )
        
        # Parse the JSON response
        lesson_plan = json.loads(response.choices[0].message.content)
        
        print_status("✓ Lesson plan generated successfully", "STAGE1")
        return lesson_plan
        
    except Exception as e:
        print_status(f"✗ Error generating lesson plan: {e}", "ERROR")
        raise

def save_lesson_plan(lesson_plan: dict) -> str:
    """
    Save the lesson plan to the designated JSON file
    
    Args:
        lesson_plan (dict): The lesson plan data
        
    Returns:
        str: The filepath where the lesson plan was saved
    """
    filepath = config.LESSON_PLAN_FILE
    save_json(lesson_plan, filepath)
    print_status(f"✓ Lesson plan saved to: {filepath}", "STAGE1")
    return filepath

def main():
    """Test function for Stage 1 - Pedagogical Agent"""
    if not validate_environment():
        return
    
    # Clean up all previous files when starting Stage 1 (fresh start)
    cleanup_all_generated_files()
    
    # Test with sample topic
    test_topic = "Binary search [2, 4, 5, 6, 8] search element = 4"
    
    try:
        print_status("Starting Stage 1: Pedagogical Agent", "STAGE1")
        
        # Generate lesson plan
        lesson_plan = generate_lesson_plan(test_topic)
        
        # Display summary
        print_status(f"Generated lesson plan:", "STAGE1")
        print(f"  Title: {lesson_plan['video_title']}")
        print(f"  Objective: {lesson_plan['learning_objective']}")
        print(f"  Scenes: {len(lesson_plan['scenes'])}")
        
        # Save to file
        filepath = save_lesson_plan(lesson_plan)
        
        print_status("Stage 1 completed successfully!", "STAGE1")
        
    except Exception as e:
        print_status(f"Stage 1 failed: {e}", "ERROR")

if __name__ == "__main__":
    main() 