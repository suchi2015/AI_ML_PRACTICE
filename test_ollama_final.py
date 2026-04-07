import requests
import json
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:latest"

def get_prompt(user_question, user_id=None):
    return f"""[INST] You are a SQL generator. Return ONLY a valid PostgreSQL SELECT query for this schema:
Table: plans_plan
Columns: plan_name, price, data_limit_gb, validity_days, status

Mapping:
- If user mentions "GB", use column "data_limit_gb".
- If user mentions "Days", use column "validity_days".
- Always filter by status = 'active'.
- Return ONLY the query. No explanation. Limit 5.

User Question: {user_question}
SQL Query: [/INST]"""

def test_ollama(question):
    print(f"\n--- Testing Question: {question} ---")
    prompt = get_prompt(question, user_id="test-user-id")
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": MODEL_NAME, "prompt": prompt, "stream": False, "options": {"temperature": 0.1}},
            timeout=90
        )
        if response.status_code == 200:
            res_json = response.json()
            raw_text = res_json.get("response", "").strip()
            print(f"Generated SQL: {raw_text}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"FAILED: {str(e)}")

def test_consistency(question, db_result, count=3):
    print(f"\n--- Testing Consistency for: {question} ({count} times) ---")
    db_json = json.dumps(db_result, indent=2)
    prompt = f"""[INST] Task: You are a professional Telecom Chatbot.
Based on this JSON data: {db_json}
Provide a simple bulleted list of the plans for this question: {question}

Rules:
1. Start directly with the bulleted list.
2. Format each line as: • [Plan Name]: [Data], [Validity], [Price]
3. NO HTML tables. NO markdown code blocks. NO conversational preamble. [/INST]"""
    
    responses = []
    for i in range(count):
        try:
            response = requests.post(
                OLLAMA_URL,
                json={"model": MODEL_NAME, "prompt": prompt, "stream": False, "options": {"temperature": 0, "seed": 42, "num_predict": 500}},
                timeout=90
            )
            response.raise_for_status()
            res_text = response.json().get('response', '').strip()
            responses.append(res_text)
            print(f"Run {i+1}: {res_text[:50]}...")
        except Exception as e:
            print(f"Error: {e}")
    
    if len(set(responses)) == 1:
        print("SUCCESS: All responses are identical.")
    else:
        print(f"WARNING: Responses varied! {len(set(responses))} distinct styles found.")

if __name__ == "__main__":
    sample_data = [{"plan_name": "Premium 5G", "data_limit_gb": 1.5, "validity_days": 28, "price": 299}]
    test_consistency("show me some 1.5gb plans", sample_data)
