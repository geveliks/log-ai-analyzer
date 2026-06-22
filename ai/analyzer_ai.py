import json
from ai.client import call_ai
from ai.prompts import SYSTEM_PROMPT

def build_ai_prompt(logs, stats):
    return f"""
You are a senior SRE engineer.

Return ONLY valid JSON:

{{
  "summary": "short description",
  "root_cause": "main cause",
  "impact": "impact description",
  "severity": "LOW|MEDIUM|HIGH|CRITICAL",
  "recommendations": ["..."]
}}

LOGS:
{logs}

STATS:
{stats}
"""

def run_ai_analysis(logs, stats):
    prompt = build_ai_prompt(logs, stats)
    response = call_ai(prompt)

    
    response = response.strip()

    if response.startswith("```json"):
        response = response.replace("```json", "", 1)

    if response.startswith("```"):
        response = response.replace("```", "", 1)

    if response.endswith("```"):
        response = response[:-3]

    response = response.strip()

    try:
        return json.loads(response)
    except Exception:
        return {
            "error": "AI returned invalid JSON",
            "raw": response
        }