from ai.client import call_ai
from ai.prompts import SYSTEM_PROMPT

def build_ai_prompt(logs, stats):
    return f"""
{SYSTEM_PROMPT}

LOGS:
{logs}

STATS:
{stats}

Analyze this incident and provide a report.
"""

def run_ai_analysis(logs, stats):
    prompt = build_ai_prompt(logs, stats)
    return call_ai(prompt)