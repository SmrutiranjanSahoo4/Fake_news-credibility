# AI Fake News Credibility Analyzer

An explainable AI system for detecting misinformation and assessing article credibility. Built with Python, Streamlit, and optional LLM integration for explainable reasoning.

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Environment Variables](#environment-variables)
- [Usage](#usage)
- [Supported Inputs](#supported-inputs)
- [Example](#example)
- [Detection Techniques](#detection-techniques)
- [Output Metrics](#output-metrics)
- [Future Improvements](#future-improvements)
- [Educational Purpose](#educational-purpose)
- [Skills Demonstrated](#skills-demonstrated)

## Features

- AI Credibility Reasoning: LLM-assisted explainable verdicts and confidence estimates.
- Pattern Analysis: Detects clickbait, emotional manipulation, conspiratorial framing, and other linguistic signals.
- Evidence Analysis: Evaluates references, statistics, and sourcing quality.
- Claim Extraction: Extracts and scores individual factual claims with rationale.
- Aggregation Engine: Combines module outputs into a final credibility score and verdict.
- Interactive Streamlit dashboard for step-by-step inspection.

## Architecture

Processing pipeline:

```
News Article
  ├─ Text preprocessing
  ├─ Pattern analysis
  ├─ Evidence analysis
  └─ Claim extraction
     └─> AI credibility reasoning
         └─> Aggregation engine
             └─> Streamlit dashboard
```

## Project Structure

```
project/
├── fake_news.py        # Core credibility analysis pipeline
├── fake_news_ui.py     # Streamlit dashboard UI
├── requirements.txt    # Python dependencies
├── .env                # API keys (not checked into VCS)
└── README.md           # This file
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-fake-news-analyzer.git
cd ai-fake-news-analyzer
```

2. Create and activate a virtual environment

Linux / macOS:

```bash
python -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root with any required API keys, for example:

```
MISTRAL_API_KEY=your_api_key_here
```

## Usage

Run the dashboard:

```bash
streamlit run fake_news_ui.py
```

Or run the core pipeline on text (example):

```bash
python fake_news.py --input "<text or path/to/file>"
```

## Supported Inputs

- Manual text input
- TXT file upload
- PDF file upload

## Example

Example input (toy):

```
BREAKING NEWS!!!

Scientists revealed a shocking secret cure that the government is hiding from the public.

Experts say this miracle treatment works 100% and pharmaceutical companies do not want you to know the truth.

Act now before it's too late!!!
```

Expected detections: clickbait language, emotional manipulation, weak sourcing, conspiratorial framing.

## Detection Techniques

| Module             | Techniques                                |
| ------------------ | ----------------------------------------- |
| Pattern Analysis   | Clickbait, conspiratorial / emotional text|
| Evidence Analysis  | Reference quality, statistical claims     |
| Claim Analysis     | Claim extraction and per-claim scoring    |
| LLM Analysis       | Explainable reasoning and mitigation tips |
| Aggregation Engine | Score normalization and final verdict     |

## Output Metrics

- Credibility Score
- Risk Score
- LLM Confidence
- Final Verdict (credible / suspicious / misinformation)
- Claim-level analyses and evidence breakdown

## Future Improvements

- Integrate real-time fact-checking APIs
- Source credibility scoring and reputation feeds
- Web article scraping and pipeline automation
- Benchmarking against labeled misinformation datasets
- ML-based classifiers and knowledge-graph verification
- Multilingual support and browser-extension integration

## Educational Purpose

This project is intended for defensive research, education, and explainable-AI experiments. Use responsibly and ethically.

## Skills Demonstrated

- Python & NLP preprocessing
- LLM integration and prompt engineering
- Explainable AI design and evaluation
- Streamlit dashboard development
- Modular, testable architecture

---