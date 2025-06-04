from flask import Flask, render_template, request, send_file, redirect
import requests
import json
import os
import pandas as pd
import re
import io
import openpyxl

app = Flask(__name__)
app.secret_key = os.urandom(24)

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"

# Global variable to store test cases
stored_test_cases = []

def get_test_cases_from_mistral(user_story):
    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }
    prompt_template = """
Generate test cases in JSON format for the following user story.
Output must be a JSON array with objects having these keys:
'Sno', 'UserStory ID', 'TestCaseID', 'Testcase name', 'steps to perform' (array of strings).

User story:
"""
    data = {
        "model": "mistral-tiny",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that generates test cases from user stories."},
            {"role": "user", "content": f"{prompt_template} {user_story}"}
        ]
    }
    try:
        response = requests.post(MISTRAL_API_URL, headers=headers, json=data)
        if response.status_code == 200:
            content = response.json()["choices"][0]["message"]["content"]
            return content.strip()
        else:
            print(f"API error: {response.status_code} {response.text}")
            return ""
    except Exception as e:
        print(f"Request failed: {e}")
        return ""

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

stored_test_cases = []
stored_user_story_id = "00000"


@app.route('/testcases', methods=['POST'])
def testcases():
    global stored_test_cases, stored_user_story_id
    user_story = request.form.get('user_story')
    test_cases_raw = get_test_cases_from_mistral(user_story)

    try:
        test_cases = json.loads(test_cases_raw)

        for case in test_cases:
            user_story_id = case.get('UserStory ID', '')

            original_tc_id = case.get('TestCaseID', '')
            match = re.search(r'(\d+)$', original_tc_id)
            number_part = match.group(1) if match else '001'
            us_part = user_story_id.replace('US-', '') if user_story_id else '00000'
            case['TestCaseID'] = f"TC-{us_part}-{number_part}"

            testcase_name = case.get('Testcase name', '')
            if testcase_name.startswith(original_tc_id):
                cleaned_name = testcase_name[len(original_tc_id):].strip(" -")
                case['Testcase name'] = cleaned_name

        stored_test_cases = test_cases
        stored_user_story_id = user_story_id.replace('US-', '') if user_story_id else "00000"

    except Exception as e:
        print(f"Failed to parse test cases: {e}")
        test_cases = []

    return render_template('index.html', user_story=user_story, test_cases=test_cases)

@app.route("/download-excel", methods=["GET"])
def download_excel():
    if not stored_test_cases:
        return redirect("/")

    data_for_excel = []
    for case in stored_test_cases:
        row = case.copy()
        if isinstance(row["steps to perform"], list):
            row["steps to perform"] = " | ".join(row["steps to perform"])
        data_for_excel.append(row)

    df = pd.DataFrame(data_for_excel)

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name="TestCases")

    output.seek(0)
    filename = f"TestCases_US{stored_user_story_id}.xlsx"
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        download_name=filename,
        as_attachment=True
    )

if __name__ == '__main__':
    app.run(debug=True)