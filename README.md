# AI Resume Analyzer

An AI-powered Resume Analyzer built using the OpenAI API. The application analyzes resumes and provides structured feedback to help evaluate strengths, weaknesses, and areas for improvement.

## Features

* AI-powered resume analysis
* Structured JSON responses
* Modular and scalable project architecture
* Environment-based configuration
* Production-ready project structure
* Built with the OpenAI Python SDK

## Project Structure

```text
src/
├── analysers/
├── config/
├── models/
├── parser/
├── prompts/
├── services/
├── utils/
├── validators/
└── main.py
```

## Prerequisites

* Python 3.11 or later
* OpenAI API Key

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ai-resume-analyzer
```

Create and activate a virtual environment:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

(Windows users can create `.env` manually by copying the contents of `.env.example`.)

Required variables:

```text
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-5.5
```

## Running the Project

```bash
python src/main.py
```

## Current Milestone

### M1 – Stable Resume Analyzer

Completed:

* Stable project structure
* OpenAI SDK integration
* Environment configuration
* Structured outputs
* Git workflow established
* Production-ready configuration

## Roadmap

* Resume Parsing Improvements
* Skill Extraction
* ATS Compatibility Score
* Job Description Matching
* Resume Recommendations
* PDF & DOCX Support
* Batch Resume Analysis

## Security

* Never commit `.env`.
* Store API keys only in environment variables.
* Use `.env.example` to document required configuration.

## License

For learning and portfolio purposes.
