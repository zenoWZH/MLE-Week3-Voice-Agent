# Week 3: Voice Agent Development

**Machine Learning Engineer in Generative AI Era - Professional Homework Repository**

Build a production-ready voice interface for your research agent using ASR and TTS.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Learning Objectives](#learning-objectives)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Repository Structure](#repository-structure)
- [Assignment Structure](#assignment-structure)
- [Deliverables](#deliverables)
- [Grading Rubric](#grading-rubric)
- [Getting Started](#getting-started)
- [Resources](#resources)

---

## Overview

### What You'll Build

This week, you'll develop a voice-enabled research agent with:
- **Speech Recognition** using OpenAI Whisper
- **Text-to-Speech** using pyttsx3 or Coqui TTS
- **Conversation Memory** for multi-turn dialogues
- **FastAPI Server** for HTTP voice interface
- **Async Processing** for low-latency responses

### Why This Matters

Voice interfaces make AI systems more accessible and natural. Adding voice to your research agent enables hands-free operation, accessibility for users with disabilities, and more engaging interactions.

### Time Estimate

- **Core Assignment:** 10-14 hours
- **Optional Enhancements:** 2-4 hours
- **Total:** 12-18 hours

---

## Learning Objectives

By the end of this week, you will be able to:

1. **✓ Implement Speech Recognition**
   - Use Whisper for ASR
   - Handle multiple languages
   - Optimize for accuracy and speed

2. **✓ Generate Natural Speech**
   - Use pyttsx3 for offline TTS
   - Adjust voice parameters
   - Save audio to files

3. **✓ Build Voice API**
   - Create FastAPI endpoints
   - Handle audio uploads
   - Return audio responses

4. **✓ Manage Conversations**
   - Track 5-turn history
   - Manage sessions
   - Format context for LLMs

5. **✓ Optimize Performance**
   - Use async/await
   - Achieve <3s latency
   - Monitor performance

---

## Prerequisites

### Required Knowledge
- Python programming
- Basic async/await concepts
- HTTP APIs basics

### Required Software
- **Python:** 3.9+
- **ffmpeg:** For audio processing
- **Git:** Version control

### Completed Assignments
- Week 1: Prompt engineering
- Week 2: OCR pipeline (for document integration)

---

## Installation

### Quick Start

```bash
# 1. Navigate to repository
cd Week3_Homework

# 2. Install ffmpeg (required for audio)
# macOS:
brew install ffmpeg

# Ubuntu:
sudo apt update && sudo apt install ffmpeg

# 3. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment
cp .env.example .env

# 6. Verify installation
python -c "import whisper; print('✓ Setup complete!')"
```

---

## Repository Structure

```
Week3_Homework/
├── notebooks/              # Jupyter notebooks
│   ├── 00_setup_verification.ipynb
│   ├── 01_speech_recognition.ipynb
│   ├── 02_text_to_speech.ipynb
│   ├── 03_fastapi_skeleton.ipynb
│   ├── 04_conversation_memory.ipynb
│   ├── 05_async_processing.ipynb
│   ├── 06_complete_voice_agent.ipynb
│   └── 07_research_agent_integration.ipynb
│
├── src/                    # Python modules
│   ├── __init__.py
│   ├── asr_client.py
│   ├── tts_engine.py
│   ├── conversation_manager.py
│   ├── voice_agent.py
│   └── utils.py
│
├── outputs/                # Deliverables
│   ├── voice_agent_demo.md
│   ├── latency_report.md
│   ├── conversation_examples.md
│   └── homework_reflection.md
│
├── docs/                   # Documentation
│   ├── setup_guide.md
│   └── troubleshooting.md
│
└── data/                   # Audio files
```

---

## Assignment Structure

### Notebook 00: Setup Verification (30 min)
- Verify Whisper installation
- Test audio libraries
- Check TTS engines

### Notebook 01: Speech Recognition (2 hours)
- Basic Whisper usage
- Language detection
- Timestamp extraction

### Notebook 02: Text-to-Speech (1.5 hours)
- pyttsx3 basics
- Voice customization
- Save audio files

### Notebook 03: FastAPI Server (2 hours)
- Create endpoints
- Handle file uploads
- Return audio responses

### Notebook 04: Conversation Memory (2 hours)
- Track conversation history
- Session management
- Context formatting

### Notebook 05: Async Processing (2 hours)
- Async/await patterns
- Performance optimization
- Latency monitoring

### Notebook 06: Complete Voice Agent (2 hours)
- Integrate all components
- End-to-end pipeline
- Testing

### Notebook 07: Research Integration (1.5 hours)
- Connect to Week 2 documents
- Voice-enabled queries
- Prepare for Week 4 RAG

---

## Deliverables

### 1. Voice Agent Demo (`voice_agent_demo.md`) - 25%
- Architecture diagram
- 3+ demo scenarios
- Audio samples
- Features implemented

### 2. Latency Report (`latency_report.md`) - 25%
- Component benchmarks
- Optimization strategies
- Performance targets
- Trade-off analysis

### 3. Conversation Examples (`conversation_examples.md`) - 25%
- Multi-turn dialogues
- Edge cases
- User experience insights
- Context retention demos

### 4. Homework Reflection (`homework_reflection.md`) - 10%
- Learning assessment
- Time tracking
- Challenges faced
- Code quality review

### 5. Code Quality - 15%
- Clean, modular code
- Proper documentation
- Error handling
- Reusability

---

## Grading Rubric

**Total Points: 100**

| Component | Points | Criteria |
|-----------|--------|----------|
| ASR Implementation | 15 | Whisper working, multi-language, accurate |
| TTS Implementation | 15 | pyttsx3/Coqui working, customizable |
| Conversation Memory | 15 | 5-turn history, sessions, persistence |
| FastAPI Server | 15 | Audio upload/download, endpoints tested |
| Performance | 15 | <3s latency, async processing |
| Code Quality | 15 | Clean, documented, modular |
| Documentation | 10 | Comprehensive deliverables |

---

## Getting Started

### Day 1: Setup & ASR (3-4 hours)
1. Complete installation
2. Run notebook 00-01
3. Test Whisper models
4. Gather audio samples

### Day 2: TTS & API (3-4 hours)
1. Complete notebooks 02-03
2. Build FastAPI server
3. Test endpoints

### Day 3: Memory & Optimization (3-4 hours)
1. Complete notebooks 04-05
2. Implement conversation tracking
3. Optimize latency

### Day 4: Integration (3-4 hours)
1. Complete notebooks 06-07
2. Build complete pipeline
3. Connect to research agent

### Day 5: Documentation (2-3 hours)
1. Complete all deliverables
2. Record demos
3. Submit assignment

---

## Resources

### Documentation
- **Whisper:** https://github.com/openai/whisper
- **FastAPI:** https://fastapi.tiangolo.com/
- **pyttsx3:** https://pypi.org/project/pyttsx3/

### Tutorials
- [Whisper Tutorial](https://platform.openai.com/docs/guides/speech-to-text)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Async Python](https://realpython.com/async-io-python/)

---

**Questions? Issues? Need Help?**

- 📧 Email: [instructor@course.edu]
- 💬 Discussion Forum: [Link]
- 🏢 Office Hours: [Schedule]

---

**Version:** 1.0.0  
**Last Updated:** [Date]  
**Maintained by:** Course Staff

---

## 🗂️ Example Tools & Libraries

- **Web Scraping:** requests, BeautifulSoup, scrapy, arxiv.py, trafilatura
- **OCR:** pytesseract, Surya, OpenAI GPT-4o (Vision)
- **Data Cleaning:** pandas, regex, MinHash, langdetect, spaCy
- **Deduplication:** datasketch (MinHash)
- **ASR (optional):** Whisper, faster-whisper, Google Speech API

---

## 🔬 Real-World Pipeline (Case Study: LLaMA 4)

- **Data sources:** Web pages, PDFs, images, proprietary datasets
- **Filtering:** MinHash for deduplication, language classification, PII removal
- **Volume:** Up to 40 trillion tokens for frontier models
- **Multimodal:** Modern LLMs train on both text and images (Scout, Maverick models)
- **Ablation Studies:** Analyze which data types help most; report what improves performance

---

## 🧑‍💻 How to Run This Week’s Code

1. **Clone the repository:**  
   ```bash
   git clone <your-class-repo-url>
   cd <repo>
   ```

2. **Open the notebook:**  
   - [`class_3_lecture.ipynb`](./class_3_lecture.ipynb) — Guided code and explanations
   - Use any GPU-enabled Colab/Kaggle or your local Python environment

3. **Install dependencies:**
   - Most are installable via pip (`pip install tesseract pandas trafilatura datasketch ...`)
   - For Tesseract, follow [install instructions here](https://github.com/tesseract-ocr/tesseract)

---

## 💡 Tips & Best Practices

- **Start small:** Process a handful of papers end-to-end before scaling up
- **Check quality:** Inspect random samples of your extracted text
- **Keep it reproducible:** Save all code/scripts and document each pipeline step
- **Report what didn’t work:** List all data defects and pipeline failures for discussion

---

## 📣 Homework Submission

- Complete all code and analysis in `class_3_lecture.ipynb`
- Document defects/issues (duplicate text, OCR errors, noise) and suggest ways to fix them
- Share your best/funniest/most interesting extraction result on Discord

---

## 🏁 What’s Next?

**Next week:** You’ll move from raw data to retrieval-augmented generation (RAG)—combining LLMs with external knowledge, vector DBs, and LangChain.

---

**References:**  
- [Meta AI Blog: The LLaMA 4 Herd](https://ai.meta.com/blog/meta-llama-4/)  
- [Trafilatura](https://trafilatura.readthedocs.io/en/latest/)  
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)  
- [Surya OCR](https://github.com/VikParuchuri/surya)

---

*Questions or issues?*  
Ask on Discord or post in the project repo!

---
