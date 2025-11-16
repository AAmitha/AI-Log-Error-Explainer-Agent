# AI Log & Error Explainer Agent

A Streamlit application that uses AI to analyze error logs and provide detailed explanations, root cause analysis, fix suggestions, and sample corrected code.

## Features

- 📝 Text input for error logs
- 🔍 AI-powered error analysis
- 📊 Detailed breakdown including:
  - Error explanation
  - Root cause analysis
  - Step-by-step fix instructions
  - Sample corrected code
- ⚙️ Configurable model settings
- 📥 Download analysis results

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Set your OpenAI API key (optional, can also be set in the app):
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Enter your OpenAI API key in the sidebar (if not set as environment variable)

3. Paste your error logs in the text area

4. Click "Analyze Error" to get the AI-powered analysis

## Requirements

- Python 3.8+
- OpenAI API key
- Streamlit
- OpenAI Python library

## Configuration

- **Model Selection**: Choose between GPT-4, GPT-4 Turbo, or GPT-3.5 Turbo
- **Temperature**: Adjust the randomness of responses (0.0 = deterministic, 1.0 = creative)

