import ast

from dotenv import load_dotenv
import os
import json
import re
from groq import Groq
from streamlit import text


load_dotenv()

import streamlit as st
import os
from groq import Groq

# 🔥 Works for BOTH local + cloud
api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")

client = Groq(api_key=api_key)

MODEL = "llama-3.1-8b-instant"


# 🔥 Helper function to clean LLM output
import re

def clean_json(text):
    text = text.strip()

    # Remove markdown
    text = re.sub(r"```json|```", "", text)

    # Fix escaped quotes
    text = text.replace('\\"', '"')

    # 🔥 Remove numeric keys like 0:, 1:
    text = re.sub(r'\b\d+\s*:\s*', '', text)

    # Fix newlines inside strings
    text = re.sub(r'(?<!\\)\n', '\\n', text)

    return text

def fix_mcqs_structure(data):
    if "mcqs" in data:
        mcqs = data["mcqs"]

        if isinstance(mcqs, dict):
            mcqs = list(mcqs.values())

        fixed_mcqs = []
        for q in mcqs:
            if isinstance(q, dict):

                # 🔥 Fix options too
                options = q.get("options")
                if isinstance(options, dict):
                    q["options"] = list(options.values())

                fixed_mcqs.append(q)

        data["mcqs"] = fixed_mcqs

    return data

def normalize_output(data):
    if not isinstance(data, dict):
        return data

    # Fix mcqs
    mcqs = data.get("mcqs", [])

    # If dict → convert to list
    if isinstance(mcqs, dict):
        mcqs = list(mcqs.values())

    fixed_mcqs = []

    for q in mcqs:
        if isinstance(q, dict):

            # Fix options
            options = q.get("options", [])
            if isinstance(options, dict):
                options = list(options.values())

            q["options"] = options
            fixed_mcqs.append(q)

    data["mcqs"] = fixed_mcqs

    return data

class GeneratorAgent:
    def generate(self, input_data, feedback=None):
        grade = input_data["grade"]
        topic = input_data["topic"]

        prompt = f"""
You are an AI that MUST return strictly valid JSON.

Task:
Generate educational content.

Grade: {grade}
Topic: {topic}

Requirements:
- Use simple language suitable for Grade {grade}
- Provide 1 short explanation (no long paragraphs)
- Provide exactly 2 MCQs

STRICT OUTPUT RULES:
- Return ONLY JSON (no text before or after)
- Do NOT use markdown (no ```json)
- Do NOT use numbered keys like 0:, 1:
- mcqs MUST be a list []
- Each MCQ must be a proper JSON object
- Do NOT include line breaks inside strings
- Use \\n if needed instead of actual new lines
- Ensure valid JSON format (parsable with json.loads)

FORMAT:
{{
  "explanation": "single paragraph explanation",
  "mcqs": [
    {{
      "question": "question text",
      "options": ["A", "B", "C", "D"],
      "answer": "A"
    }},
    {{
      "question": "question text",
      "options": ["A", "B", "C", "D"],
      "answer": "B"
    }}
  ]
}}

Feedback: {feedback if feedback else "None"}
"""

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        text = response.choices[0].message.content
        import ast

        try:
            cleaned = clean_json(text)
            data = json.loads(cleaned)

        except:
            try:
                data = ast.literal_eval(cleaned)
            except:
                return {
                    "error": "Parsing failed",
                    "raw_output": text
                }

        # 🔥 FIX STRUCTURE HERE
        data = fix_mcqs_structure(data)
        data = normalize_output(data)
        return data

        

        


class ReviewerAgent:
    def review(self, content):
        prompt = f"""
Review this educational content:

{json.dumps(content)}

Check:
- Age appropriateness
- Clarity
- Correctness

Return ONLY valid JSON:

{{
  "status": "pass" or "fail",
  "score": 0-10,
  "feedback": ["..."]
}}
"""

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        text = response.choices[0].message.content

        import ast

        try:
            cleaned = clean_json(text)
            return json.loads(cleaned)

        except json.JSONDecodeError:
            try:
                # 🔥 fallback for Python-like output
                parsed = ast.literal_eval(cleaned)

                # Ensure required keys exist
                return {
                    "status": parsed.get("status", "fail"),
                    "score": parsed.get("score", 0),
                    "feedback": parsed.get("feedback", ["No feedback provided"])
                }
            except:
                return {
                    "status": "fail",
                    "score": 0,
                    "feedback": [
                        "Parsing failed",
                        "Raw output:",
                        text
                    ]
                }

    