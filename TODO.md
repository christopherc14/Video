# Educational Video Pipeline - TODO

## Project Implementation Steps

### ✅ COMPLETED
- [ ] Initial setup and planning

### 🔄 IN PROGRESS
- [ ] Stage 1: Pedagogical Agent Implementation

### 📋 PENDING

#### Project Infrastructure
- [ ] Create `main.py` - Main pipeline orchestrator
- [ ] Create `config.py` - Configuration and settings
- [ ] Create `utils.py` - Helper functions
- [ ] Setup output directory structure (`output/audio/`, `output/video/`)
- [ ] Create requirements without versions
- [ ] Setup environment variables handling with `load_dotenv`

#### Stage 1: Pedagogical Agent (Content & Lesson Plan)
- [ ] Create `stage1_pedagogical_agent.py`
- [ ] Implement JSON schema for lesson plan output
- [ ] Create LLM system prompt for content generation
- [ ] Test with sample topic via simple main function (e.g., "Bubble Sort on [3, 2, 1]")
- [ ] Generate `1_lesson_plan.json` output and so on...

#### Stage 2: Audio Synthesis Agent (TTS)
- [ ] Create `stage2_audio_synthesis.py`
- [ ] Implement SSML wrapping for narration
- [ ] Integrate TTS service (AWS Polly or similar)
- [ ] Process lesson plan and generate audio files
- [ ] Update JSON with audio file paths
- [ ] Generate `2_audio_plan.json` output and so on...

#### Stage 3: Animation Generation Agent (Manim)
- [ ] Create `stage3_animation_generation.py`
- [ ] Implement JSON schema for Manim code output
- [ ] Create LLM system prompt for Manim code generation
- [ ] Process scenes and generate Manim Python scripts
- [ ] Execute Manim scripts to create video clips
- [ ] Update JSON with video clip paths
- [ ] Generate `3_animation_plan.json` output and so on...

#### Stage 4: Post-Production & Assembly
- [ ] Create `stage4_post_production.py`
- [ ] Implement video-audio synchronization
- [ ] Concatenate all scene clips
- [ ] Extract master audio track
- [ ] Generate subtitles using Whisper
- [ ] Create final video with burned-in subtitles
- [ ] Generate `final_video.mp4` and `final_video.srt`

---

## How to Mark Items Complete
Replace `[ ]` with `[x]` when a task is completed.

## Notes
- Use existing `.venv` virtual environment
- Always use `gpt-4.1-mini` model
- Always use structured outputs (JSON schema)
- Reference OpenAI Agents SDK from `openai-agents-python/` directory
- Keep implementations simple and focused 
- ALways ask for the next task before starting the current task.
- Avoid Creation of README.md file. Do not create unitl I explicitly ask for it.
- Do not maintain untidy code. Always keep the code clean and readable. Do not keep adding comments all over the code.
- For now lets not Implement Agentic Solution. Not use Agent for orchestration. Instead use deterministic serial pre-defined steps.
