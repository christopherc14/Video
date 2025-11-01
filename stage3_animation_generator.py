# import json
# import os
# import subprocess
# from typing import Dict, Any, Optional

# from config import config
# from utils import load_json, save_json, print_status, validate_environment

# # Local PEFT model dependencies
# try:
#     from transformers import AutoTokenizer, AutoModelForCausalLM
#     from peft import PeftModel
#     import torch
# except Exception as e:
#     raise ImportError("Missing transformer/peft/torch packages required for local model. "
#                       "Install transformers, peft, and torch.") from e

# # Schema adapted from PLAN.md for tool-calling (kept as-is for contract)
# MANIM_CODE_SCHEMA = {
#     "type": "object",
#     "properties": {
#         "manim_code": {
#             "type": "string",
#             "description": "The complete, runnable Python code for a single Manim scene. Should be clean Python code without markdown backticks. Very strictly.",
#             "minLength": 25
#         }
#     },
#     "required": ["manim_code"],
#     "additionalProperties": False
# }

# class LocalPeftManimCodeGenerator:
#     """
#     Generate Manim code using a locally hosted fine-tuned CodeLlama (PEFT/LORA).
#     Keeps same external API used elsewhere in the codebase.
#     """

#     def __init__(self):
#         base_model_name = getattr(config, "LOCAL_BASE_MODEL", "codellama/CodeLlama-7b-hf")
#         lora_model_id = getattr(config, "LOCAL_LORA_ID", "shubham24/CodeLlama-7b-hf-manim-fine-tuned")
#         load_in_8bit = getattr(config, "LOCAL_LOAD_IN_8BIT", True)

#         print_status("Loading local PEFT model (this may take a while)...", "STAGE3")

#         # Tokenizer
#         self.tokenizer = AutoTokenizer.from_pretrained(base_model_name)
#         if self.tokenizer.pad_token is None:
#             self.tokenizer.pad_token = self.tokenizer.eos_token

#         # Load base model (try 8-bit if configured)
#         model_kwargs = {"device_map": "auto", "torch_dtype": torch.float16}
#         if load_in_8bit:
#             model_kwargs["load_in_8bit"] = True

#         base_model = AutoModelForCausalLM.from_pretrained(base_model_name, **model_kwargs)

#         # Load LoRA/PEFT weights on top
#         self.model = PeftModel.from_pretrained(base_model, lora_model_id, device_map="auto")
#         self.model.eval()

#         # Determine device
#         try:
#             self.device = next(self.model.parameters()).device
#         except StopIteration:
#             self.device = torch.device("cpu")

#         print_status(f"✓ Local PEFT model loaded on {self.device}", "STAGE3")

#     def generate_manim_code(self, scene_data: dict) -> str:
#         scene_num = scene_data.get('scene_number')
#         narration = scene_data.get('narration', "")
#         visual_suggestion = scene_data.get('visual_suggestion', "")

#         print_status(f"Generating Manim code for scene {scene_num} using local PEFT model", "STAGE3")

#         prompt = f"""You are an expert Manim developer. Create a complete, self-contained Python script for Scene{scene_num}.

# REQUIREMENTS:
# - Class name must be Scene{scene_num}
# - Use proper Manim imports (from manim import *)
# - Animation should match the visual suggestion exactly
# - Time the animation to roughly match narration length (~{len(narration.split()) * 0.5} seconds)
# - Use ONLY standard Manim colors: RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE, PINK, WHITE, BLACK, GRAY
# - Include proper wait times and smooth transitions
# - Use Rectangle, Circle, Text, Arrow objects for educational visuals
# - Ensure all color constants are properly defined in Manim
# - Avoid absolute coordinates; prefer VGroup() + arrange() for layout

# SCENE DETAILS:
# Narration: {narration}
# Visual Suggestion: {visual_suggestion}

# Return only runnable Python code (no markdown fences)."""

#         # Tokenize and move to device
#         inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True).to(self.device)

#         gen_kwargs = dict(
#             input_ids=inputs["input_ids"],
#             attention_mask=inputs.get("attention_mask"),
#             max_new_tokens=1024,
#             do_sample=True,
#             temperature=0.2,
#             top_p=0.95,
#             eos_token_id=self.tokenizer.eos_token_id,
#             pad_token_id=self.tokenizer.eos_token_id
#         )

#         with torch.no_grad():
#             out_ids = self.model.generate(**gen_kwargs)

#         decoded = self.tokenizer.decode(out_ids[0], skip_special_tokens=True)

#         # Remove prompt echo if present
#         if decoded.startswith(prompt):
#             generated = decoded[len(prompt):].strip()
#         else:
#             generated = decoded.strip()

#         # Strip common code fences
#         if generated.startswith("```"):
#             generated = generated.replace("```python", "").replace("```", "").strip()

#         print_status(f"✓ Manim code generated for scene {scene_num}", "STAGE3")
#         return generated

# # Initialize global generator
# openai_generator = LocalPeftManimCodeGenerator()

# def generate_manim_code(scene_data: dict) -> str:
#     """Wrapper for compatibility"""
#     return openai_generator.generate_manim_code(scene_data)

# def save_manim_script(scene_num: int, manim_code: str) -> str:
#     script_filename = f"scene_{scene_num}.py"
#     script_path = os.path.join(config.VIDEO_DIR, script_filename)
#     os.makedirs(os.path.dirname(script_path), exist_ok=True)

#     clean_code = manim_code.strip()
#     if clean_code.startswith("```python"):
#         clean_code = clean_code[9:]
#     if clean_code.startswith("```"):
#         clean_code = clean_code[3:]
#     if clean_code.endswith("```"):
#         clean_code = clean_code[:-3]

#     with open(script_path, 'w', encoding='utf-8') as f:
#         f.write(clean_code.strip())

#     print_status(f"✓ Manim script saved: {script_path}", "STAGE3")
#     return script_path

# def render_manim_scene(script_path: str, scene_num: int) -> str:
#     video_filename = f"scene_{scene_num}.mp4"
#     video_path = os.path.join(config.VIDEO_DIR, video_filename)

#     try:
#         print_status(f"🎬 Rendering Manim scene {scene_num}...", "STAGE3")
#         manim_binary = os.path.join(os.getcwd(), ".venv", "bin", "manim")

#         result = subprocess.run([
#             manim_binary,
#             script_path,
#             f"Scene{scene_num}",
#             "-o", video_filename,
#             "--format", "mp4",
#             "-v", "WARNING"
#         ],
#         capture_output=True,
#         text=True,
#         timeout=120
#         )

#         if result.returncode == 0:
#             print_status(f"✓ Scene {scene_num} rendered successfully", "STAGE3")
#         else:
#             print_status(f"⚠ Manim rendering had issues for scene {scene_num}", "STAGE3")
#             print(f"STDOUT: {result.stdout}")
#             print(f"STDERR: {result.stderr}")

#     except subprocess.TimeoutExpired:
#         print_status(f"⚠ Manim rendering timed out for scene {scene_num}", "STAGE3")
#     except Exception as e:
#         print_status(f"⚠ Manim rendering error for scene {scene_num}: {e}", "STAGE3")

#     return video_path

# def process_audio_plan_for_animation(audio_plan: dict) -> dict:
#     print_status("Processing audio plan for animation generation", "STAGE3")
#     animation_plan = audio_plan.copy()

#     for scene in animation_plan['scenes']:
#         scene_num = scene['scene_number']
#         manim_code = generate_manim_code(scene)
#         script_path = save_manim_script(scene_num, manim_code)
#         video_path = render_manim_scene(script_path, scene_num)
#         scene['manim_code'] = manim_code
#         scene['video_clip_path'] = video_path
#         print_status(f"✓ Processed animation for scene {scene_num}", "STAGE3")

#     return animation_plan

# def save_animation_plan(animation_plan: dict) -> str:
#     filepath = config.ANIMATION_PLAN_FILE
#     save_json(animation_plan, filepath)
#     print_status(f"✓ Animation plan saved to: {filepath}", "STAGE3")
#     return filepath

# def main():
#     if not validate_environment():
#         return
#     try:
#         print_status("Starting Stage 3: Animation Generation Agent", "STAGE3")
#         if not os.path.exists(config.AUDIO_PLAN_FILE):
#             print_status("✗ Audio plan file not found. Run Stage 2 first.", "ERROR")
#             return
#         audio_plan = load_json(config.AUDIO_PLAN_FILE)
#         animation_plan = process_audio_plan_for_animation(audio_plan)
#         print_status("Animation generation completed:", "STAGE3")
#         print(f"  Title: {animation_plan['video_title']}")
#         print(f"  Scenes processed: {len(animation_plan['scenes'])}")
#         print(f"  Manim scripts generated in: {config.VIDEO_DIR}")
#         print(f"  Note: Video rendering deferred (Manim env not setup)")
#         save_animation_plan(animation_plan)
#         print_status("Stage 3 completed successfully!", "STAGE3")
#     except Exception as e:
#         print_status(f"Stage 3 failed: {e}", "ERROR")

# if __name__ == "__main__":
#     main()


import json
import os
import subprocess
from typing import Dict, Any, Optional

# ✅ CHANGED: use Gemini SDK instead of OpenAI
import google.generativeai as genai

from config import config
from utils import load_json, save_json, print_status, validate_environment

# Schema adapted from PLAN.md for tool-calling (kept as-is for contract)
MANIM_CODE_SCHEMA = {
    "type": "object",
    "properties": {
        "manim_code": {
            "type": "string",
            "description": "The complete, runnable Python code for a single Manim scene. Should be clean Python code without markdown backticks. Very strictly.",
            "minLength": 25
        }
    },
    "required": ["manim_code"],
    "additionalProperties": False
}

# ✅ ADDED: convert general JSON schema → Gemini-compatible (no additionalProperties, optionally minLength)
def _make_gemini_schema(schema: dict) -> dict:
    import copy
    s = copy.deepcopy(schema)

    def strip_unsupported(node: dict):
        if not isinstance(node, dict):
            return
        # Remove fields Gemini's response_schema doesn't support
        node.pop("additionalProperties", None)
        # If you still see validation issues, uncomment the line below:
        if node.get("type") == "string": node.pop("minLength", None)

        # Recurse
        if "items" in node:
            strip_unsupported(node["items"])
        if "properties" in node and isinstance(node["properties"], dict):
            for v in node["properties"].values():
                strip_unsupported(v)

    strip_unsupported(s)
    return s

# ✅ CHANGED: configure Gemini
genai.configure(api_key=getattr(config, "GEMINI_API_KEY", None) or os.environ.get("GEMINI_API_KEY", ""))

class GeminiManimCodeGenerator:
    """
    Generates complete, executable Manim Python scenes using the Gemini 2.5 Pro model.
    Ensures structured JSON output compliant with MANIM_CODE_SCHEMA and consistent
    layout rules (VGroup, arrange, centered visuals, zero-overlap).
    """

    def __init__(self):
        """Initialize Gemini model with a JSON response schema compatible with MANIM_CODE_SCHEMA."""
        gemini_schema = _make_gemini_schema(MANIM_CODE_SCHEMA)  # ✅ ADDED: use sanitized schema
        self.model = genai.GenerativeModel(
            model_name=getattr(config, "GEMINI_MODEL", "gemini-2.5-pro"),
            generation_config={
                # Force JSON shaped output
                "response_mime_type": "application/json",
                "response_schema": gemini_schema,  # ✅ CHANGED: pass sanitized schema
                # You can tune temperature/top_p here if needed
            },
            system_instruction=(
                # Preserve your strict system constraints from before
                "You are a professional Manim layout engineer. "
                "You must never use fixed coordinates (like LEFT*2, UP*1) for positioning. "
                "Always use VGroup and arrange() for layout alignment. "
                "Every scene must be visually centered and symmetric. "
                "Your goal is zero overlap and consistent scaling across all objects."
            ),
        )

    def generate_manim_code(self, scene_data: dict) -> str:
        """
        Generate Manim code for a single scene using Gemini 2.5 Pro (JSON structured).
        Keeps the same signature and print_status semantics as the OpenAI version.
        """
        scene_num = scene_data['scene_number']
        narration = scene_data['narration']
        visual_suggestion = scene_data['visual_suggestion']

        print_status(f"Generating Manim code for scene {scene_num} using Gemini 2.5 Pro", "STAGE3")

        # Keep the same prompt intent/content as your previous user_prompt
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
- Be very very careful, and avoid any case of overlapping of shapes, and other mistakes.
- Do NOT use fixed absolute coordinates like LEFT*2 or UP*3; prefer VGroup() + arrange() for layout

SCENE DETAILS:
Narration: {narration}
Visual Suggestion: {visual_suggestion}

CRITICAL: Only use predefined Manim color constants like RED, BLUE, GREEN, YELLOW, WHITE, etc. Do not use undefined colors like LIGHT_BLUE.

Return a JSON object with a single key 'manim_code' whose value is the complete runnable Python code (no markdown)."""

        try:
            response = self.model.generate_content(user_prompt)

            # Robust extraction: Gemini should return pure JSON per schema; handle minor deviations
            data = self._safe_parse_json_response(response)
            if not isinstance(data, dict) or "manim_code" not in data:
                raise ValueError("Gemini response did not contain 'manim_code' in JSON object.")
            manim_code = data["manim_code"].strip()
            print_status(f"✓ Manim code generated for scene {scene_num}", "STAGE3")
            return manim_code

        except Exception as e:
            print_status(f"✗ Error generating Manim code for scene {scene_num}: {e}", "ERROR")
            raise

    def _safe_parse_json_response(self, response) -> Dict[str, Any]:
        """
        Gemini typically returns response.text as the JSON payload when response_mime_type is JSON.
        Still, be defensive: try response.text, then fall back to candidates/parts if needed.
        """
        # Primary path
        if hasattr(response, "text") and response.text:
            txt = response.text.strip()
            # Some rare cases include code fences; strip if present
            if txt.startswith("```"):
                txt = txt.strip("`").strip()
                # Remove optional 'json' language tag remnants
                if txt.startswith("json"):
                    txt = txt[4:].strip()
            return json.loads(txt)

        # Fallback: inspect candidates/parts
        try:
            cand = response.candidates[0]
            parts = getattr(cand.content, "parts", [])
            # Find first text part that looks like JSON
            for p in parts:
                if hasattr(p, "text") and p.text:
                    t = p.text.strip()
                    if t.startswith("```"):
                        t = t.strip("`").strip()
                        if t.startswith("json"):
                            t = t[4:].strip()
                    try:
                        return json.loads(t)
                    except json.JSONDecodeError:
                        continue
        except Exception:
            pass

        # Last resort: raise with a compact debug hint
        raise ValueError("Unable to parse JSON from Gemini response.")

# --- Keep the rest of your pipeline identical ---

# Initialize global generator with the same variable name used downstream
# (so you don't have to touch other parts of the codebase)
openai_generator = GeminiManimCodeGenerator()

def generate_manim_code(scene_data: dict) -> str:
    """Wrapper for compatibility (unchanged)"""
    return openai_generator.generate_manim_code(scene_data)

def save_manim_script(scene_num: int, manim_code: str) -> str:
    script_filename = f"scene_{scene_num}.py"
    script_path = os.path.join(config.VIDEO_DIR, script_filename)
    os.makedirs(os.path.dirname(script_path), exist_ok=True)

    clean_code = manim_code.strip()
    if clean_code.startswith("```python"):
        clean_code = clean_code[9:]
    if clean_code.startswith("```"):
        clean_code = clean_code[3:]
    if clean_code.endswith("```"):
        clean_code = clean_code[:-3]

    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(clean_code.strip())

    print_status(f"✓ Manim script saved: {script_path}", "STAGE3")
    return script_path

def render_manim_scene(script_path: str, scene_num: int) -> str:
    video_filename = f"scene_{scene_num}.mp4"
    video_path = os.path.join(config.VIDEO_DIR, video_filename)

    try:
        print_status(f"🎬 Rendering Manim scene {scene_num}...", "STAGE3")
        manim_binary = os.path.join(os.getcwd(), ".venv", "bin", "manim")

        result = subprocess.run([
            manim_binary,
            script_path,
            f"Scene{scene_num}",
            "-o", video_filename,
            "--format", "mp4",
            "-v", "WARNING"
        ],
        capture_output=True,
        text=True,
        timeout=120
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
    print_status("Processing audio plan for animation generation", "STAGE3")
    animation_plan = audio_plan.copy()

    for scene in animation_plan['scenes']:
        scene_num = scene['scene_number']
        manim_code = generate_manim_code(scene)
        script_path = save_manim_script(scene_num, manim_code)
        video_path = render_manim_scene(script_path, scene_num)
        scene['manim_code'] = manim_code
        scene['video_clip_path'] = video_path
        print_status(f"✓ Processed animation for scene {scene_num}", "STAGE3")

    return animation_plan

def save_animation_plan(animation_plan: dict) -> str:
    filepath = config.ANIMATION_PLAN_FILE
    save_json(animation_plan, filepath)
    print_status(f"✓ Animation plan saved to: {filepath}", "STAGE3")
    return filepath

def main():
    if not validate_environment():
        return
    try:
        print_status("Starting Stage 3: Animation Generation Agent", "STAGE3")
        if not os.path.exists(config.AUDIO_PLAN_FILE):
            print_status("✗ Audio plan file not found. Run Stage 2 first.", "ERROR")
            return
        audio_plan = load_json(config.AUDIO_PLAN_FILE)
        animation_plan = process_audio_plan_for_animation(audio_plan)
        print_status("Animation generation completed:", "STAGE3")
        print(f"  Title: {animation_plan['video_title']}")
        print(f"  Scenes processed: {len(animation_plan['scenes'])}")
        print(f"  Manim scripts generated in: {config.VIDEO_DIR}")
        print(f"  Note: Video rendering deferred (Manim env not setup)")
        save_animation_plan(animation_plan)
        print_status("Stage 3 completed successfully!", "STAGE3")
    except Exception as e:
        print_status(f"Stage 3 failed: {e}", "ERROR")

if __name__ == "__main__":
    main()