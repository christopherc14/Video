Automated Educational Video Pipeline: A Detailed PlanThis document outlines a robust, four-stage pipeline for automatically generating educational videos from a topic. Each stage is designed to be a modular component that performs a specific task and passes a structured JSON artifact to the next stage, ensuring reliability and consistency.Stage 1: Pedagogical Agent (Content & Lesson Plan)Objective: To convert a high-level user topic into a structured, scene-by-scene lesson plan that will serve as the foundation for the entire video.LLM System Prompt:You are a master educator and curriculum designer specializing in computer science. Your task is to take a complex topic and break it down into a series of simple, logical scenes for an animated video. For each scene, you must provide a clear, concise narration script and a descriptive suggestion for the visual animation.

You MUST respond with a single, valid JSON object that adheres to the provided schema. Do not add any text or explanations outside of the JSON structure. The narration should be engaging and easy for a beginner to understand.
JSON Schema for LLM Output:This schema defines the structure for the lesson plan. It will be passed to the LLM to enforce the output format.{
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
          "additionalProperties": false
        }
      }
    },
    "required": [
      "video_title",
      "learning_objective",
      "scenes"
    ],
    "additionalProperties": false
  },
  "strict": true
}
Example Output (1_lesson_plan.json){
  "video_title": "Visualizing Bubble Sort",
  "learning_objective": "Understand how Bubble Sort works by sorting an array through adjacent swaps.",
  "scenes": [
    {
      "scene_number": 1,
      "narration": "Let's learn Bubble Sort! We'll start with the array: 3, 2, 1, 4, 5.",
      "visual_suggestion": "Display the title 'Bubble Sort'. Show the array elements [3, 2, 1, 4, 5] in clearly labeled boxes."
    },
    {
      "scene_number": 2,
      "narration": "First, we compare 3 and 2. Since 3 is larger, they swap.",
      "visual_suggestion": "Highlight the boxes for 3 and 2. Animate them swapping positions. The array on screen updates to [2, 3, 1, 4, 5]."
    }
  ]
}
Stage 2: Audio Synthesis Agent (TTS)Objective: To generate expressive audio from the narration script.Process Clarification: Narration to Expressive SSMLTo address your first doubt: we do not simply reuse the narration. We enhance it to create more engaging audio. There are two methods for this:Method 1 (Simple & Reliable): Use a rule-based system to wrap the existing narration text in basic <speak> tags. Then, use a Text-to-Speech (TTS) service's built-in "neural" voice engine (like AWS Polly's Neural voices), which automatically adds natural-sounding intonation. This is the most straightforward approach.Method 2 (Advanced & Expressive): Use a second LLM call.LLM Prompt: "You are an expert voice actor. Take the following text and convert it into SSML. Add emphasis, pauses, and changes in prosody to make it sound engaging and educational. Original Text: '{narration_text_from_previous_step}'"This method gives you fine-grained control over the audio delivery but adds a step.For this plan, we will assume Method 1 for simplicity and reliability. The system will programmatically add the ssml_script and voice_file_path to the JSON.Example Output (2_audio_plan.json)This is not an LLM output, but the result of a script processing 1_lesson_plan.json.{
  "video_title": "Visualizing Bubble Sort",
  "learning_objective": "...",
  "scenes": [
    {
      "scene_number": 1,
      "narration": "Let's learn Bubble Sort! We'll start with the array: 3, 2, 1, 4, 5.",
      "visual_suggestion": "...",
      "ssml_script": "<speak>Let's learn Bubble Sort! We'll start with the array: 3, 2, 1, 4, 5.</speak>",
      "voice_file_path": "output/audio/scene_1.mp3"
    },
    {
      "scene_number": 2,
      "narration": "First, we compare 3 and 2. Since 3 is larger, they swap.",
      "visual_suggestion": "...",
      "ssml_script": "<speak>First, we compare 3 and 2. Since 3 is larger, they swap.</speak>",
      "voice_file_path": "output/audio/scene_2.mp3"
    }
  ]
}
Stage 3: Animation Generation Agent (Manim)Objective: To generate Python code for the Manim animation library that visually represents the visual_suggestion.LLM System Prompt:You are an expert Manim developer. Your task is to write a complete, self-contained Python script that generates an animation for a single scene. The script must define a Manim Scene class. You will be given the narration and a visual suggestion. The animation you create should visually match the suggestion and be timed to roughly match the length of the narration.

You MUST respond with a single, valid JSON object that adheres to the provided schema. The 'manim_code' field must contain the full Python code as a string.
JSON Schema for LLM Output:{
  "name": "manim_code_schema",
  "schema": {
    "type": "object",
    "properties": {
      "manim_code": {
        "type": "string",
        "description": "The complete, runnable Python code for a single Manim scene. Make sure the code is present inside a code cell (enclosed with markdown back ticks).",
        "minLength": 8
      }
    },
    "required": [
      "manim_code"
    ],
    "additionalProperties": false
  },
  "strict": true
}
Example Output (3_animation_plan.json)The system iterates through scenes in 2_audio_plan.json, calls the LLM for each, and appends the result.{
  "video_title": "Visualizing Bubble Sort",
  "learning_objective": "...",
  "scenes": [
    {
      "scene_number": 1,
      "narration": "...",
      "visual_suggestion": "...",
      "ssml_script": "...",
      "voice_file_path": "output/audio/scene_1.mp3",
      "manim_code": "from manim import *\n\nclass Scene1(Scene):\n    def construct(self):\n        title = Text('Bubble Sort').to_edge(UP)\n        arr = VGroup(*[Text(str(x)) for x in [3, 2, 1, 4, 5]]).arrange(RIGHT)\n        self.play(Write(title))\n        self.play(FadeIn(arr, shift=DOWN))\n        self.wait(2)",
      "video_clip_path": "output/video/scene_1.mp4"
    },
    {
      "scene_number": 2,
      "narration": "...",
      "visual_suggestion": "...",
      "ssml_script": "...",
      "voice_file_path": "output/audio/scene_2.mp3",
      "manim_code": "from manim import *\n\nclass Scene2(Scene):\n    def construct(self):\n        # Code to highlight and swap 3 and 2\n        self.wait(4)",
      "video_clip_path": "output/video/scene_2.mp4"
    }
  ]
}
Stage 4: Post-Production & AssemblyObjective: To combine all generated assets into a final video with synchronized audio and subtitles.Process Clarification: SynchronizationTo address your second doubt, here is the precise, robust workflow for synchronization:Render Assets: The system first renders all the individual, silent video clips (scene_1.mp4, scene_2.mp4, etc.) from the Manim code. The audio clips (scene_1.mp3, etc.) are already generated.Create Synchronized Scene Clips: For each scene, use a library like MoviePy to create a new, temporary video clip. This is done by taking the silent video clip for that scene and setting its audio to the corresponding audio clip.clip = VideoFileClip("scene_1.mp4")audio = AudioFileClip("scene_1.mp3")synced_clip = clip.set_audio(audio)This ensures the audio for scene 1 is perfectly aligned with the video for scene 1.Concatenate Synced Clips: Combine all the synchronized scene clips into one final video sequence.final_video = concatenate_videoclips([synced_clip_1, synced_clip_2, ...])Extract Final Audio: Extract the complete, combined audio track from this final video. This single audio file is what you'll use for transcription.Generate Timed Subtitles: Send this final audio track to a service like OpenAI's Whisper. Whisper will return a transcript with precise start and end timestamps for every word or phrase.Format SRT: Convert Whisper's output into the standard .srt file format. Because the subtitles were generated from the final audio track, their timing will be perfectly synchronized with the final video.Final Outputs:final_video.mp4: The fully assembled video file.final_video.srt: The corresponding subtitle file.

MORE DETAILS REGARDING SUBTITLE SYNCING:
Of course. Let's walk through that final stage step-by-step with a concrete example. I'll make it as clear as possible.

The core idea is that we are building the final video like a sandwich, layer by layer, to make sure everything lines up perfectly.

### **Setting the Stage: The Assets We Have**

Imagine Stage 4 begins. Our system has successfully generated all the individual pieces for our 2-scene "Bubble Sort" video. In our project folder, we now have:

  * **Silent Video Clips:**
      * `scene_1.mp4` (a silent animation of the title and initial array)
      * `scene_2.mp4` (a silent animation of the first swap)
  * **Narration Audio Clips:**
      * `scene_1.mp3` (audio of the narration: "Let's learn Bubble Sort\!...")
      * `scene_2.mp3` (audio of the narration: "First, we compare 3 and 2...")
  * **The Original Script (Our Ground Truth):**
      * The `narration` text inside our `1_lesson_plan.json` file.

**Our Goal:** Combine these pieces into one `final_video.mp4` where the video, audio, and subtitles are all perfectly synchronized.

-----

### **The Walkthrough: Step-by-Step Assembly**

#### **Step 1: Create Synchronized Clips**

We can't just stitch all the video clips together and then lay the audio on top. The timing will be slightly off. Instead, we first marry the audio and video for *each scene individually*.

  * **Action:** Using a tool like **MoviePy**, we take the silent `scene_1.mp4` and set its audio track to be `scene_1.mp3`.
  * **Result:** A new, temporary file is created: `synced_clip_1.mp4`. This clip is now perfectly synchronized *within itself*.
  * **Action:** We do the exact same thing for the second scene, combining `scene_2.mp4` and `scene_2.mp3`.
  * **Result:** We get another temporary file: `synced_clip_2.mp4`.

At the end of this step, we have two short video clips, each with its own perfectly matched audio.

#### **Step 2: Assemble the Full Video**

Now we can build the main video.

  * **Action:** We use MoviePy again to concatenate (stitch together) our synchronized clips in the correct order.
  * **Result:** A single video file, let's call it `video_with_audio.mp4`. This video plays from start to finish with the full, continuous narration.

#### **Step 3: Extract the Master Audio Track (The "Why")**

This is the most important step for understanding the subtitle process.

  * **Action:** We take `video_with_audio.mp4` and use a tool (like MoviePy or FFmpeg) to pull out *just its audio track*.
  * **Result:** A single audio file: `master_audio.mp3`. This file contains the complete, uninterrupted narration for the entire video.

**Why do we do this?** To generate accurate subtitle timings, we need to give our ASR tool (Whisper) a single, continuous audio stream to analyze. Feeding it individual scene clips would result in disjointed and inaccurate timestamps.

#### **Step 4: Generate Timestamps with Whisper**

Now we use our "alignment tool".

  * **Action:** We send `master_audio.mp3` to Whisper.
  * **Crucial Point:** We are **not** asking Whisper for the *text*. We already have the perfect text from our script. We are only asking it for the **timestamps**.
  * **Result:** Whisper gives us back a list of words and their precise start and end times. For example:
      * `"Let's"`: starts at `00:00:00,500`, ends at `00:00:00,800`
      * `"learn"`: starts at `00:00:00,810`, ends at `00:00:01,100`
      * ...and so on for the entire audio file.

#### **Step 5: Create the Perfect Subtitle File (`.srt`)**

This is the hybrid magic. We combine our two perfect sources.

  * **Action:** A script takes the **perfect text** from our `1_lesson_plan.json` and the **perfect timings** from Whisper's output. It merges them.
  * **Result:** It generates the `final_video.srt` file. It looks like this:

<!-- end list -->

```srt
1
00:00:00,500 --> 00:00:03,100
Let's learn Bubble Sort! We'll start with the array: 3, 2, 1, 4, 5.

2
00:00:03,800 --> 00:00:06,500
First, we compare 3 and 2. Since 3 is larger, they swap.
```

The text is guaranteed correct (from our script), and the timing is guaranteed correct (from Whisper's analysis).

#### **Step 6: The Final Burn**

We have all the final pieces. It's time to put them together permanently.

  * **Action:** We use a powerful tool like **FFmpeg**. We give it one command that says: "Take `video_with_audio.mp4` and `final_video.srt`, and create a new video where the subtitles are 'burned' directly onto the video frames."
  * **Result:** The final, distributable file: **`final_video.mp4`**.

This file is a single, self-contained product. The video, audio, and subtitles are all locked together in perfect sync.