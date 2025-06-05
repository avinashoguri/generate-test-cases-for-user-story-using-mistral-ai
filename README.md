# Generate Test Cases from User Story using GenAI (Mistral AI - "mistral-tiny" model)

A lightweight, open-source tool that leverages Mistral AI to automatically generate high-quality test cases from user stories. This tool is designed to help developers, testers, and product teams speed up test design, ensure better coverage, and improve collaboration between QA and development.
This tool allows users to submit a user story and automatically generate QA test cases using GenAI powered by the Mistral AI `"mistral-tiny"` model. The generated test cases are displayed in a structured table for easy review and use.

<img width="1265" alt="image" src="https://github.com/user-attachments/assets/b00c5556-0e81-4dd0-b28c-d17ff66c0336" />

## Features

- Simple web interface to submit user stories.
- Integration with Mistral AI API to generate test cases.
- Displays test cases with fields: Sno, UserStory ID, TestCaseID, Testcase Name, Steps to Perform.

## Requirements

- Python 3.7+
- Flask
- requests

## Setup

1. **Clone the repository:**
    ```bash
    git clone <repo-url>
    ```

2. **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4. **Set your Mistral API key:**
    ```bash
    export MISTRAL_API_KEY=your_mistral_api_key
    ```

5. **Run the application:**
    ```bash
    python app.py
    ```

6. **Open your browser and go to:**
    ```
    http://localhost:5000
    ```

## Usage

1. Enter a user story in the provided text area (e.g., "As a user, I want to reset my password so that I can regain access to my account.").
2. Click the **Submit** button.
3. Wait for the AI to generate test cases. The results will appear in a table below the form.

## File Structure

- `app.py` - Main Flask application.
- `templates/index.html` - Frontend HTML template.
- `requirements.txt` - Python dependencies.
- `readme.md` - Project documentation.

## License

This project is for educational and demonstration purposes.

---


**Powered by Mistral AI ("mistral-tiny" model)**
