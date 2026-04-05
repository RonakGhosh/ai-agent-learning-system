from agents import GeneratorAgent, ReviewerAgent
import json
import ast


# 🔥 Safe parse (same logic as app)
def safe_parse(data):
    if isinstance(data, dict):
        return data

    if isinstance(data, str):
        try:
            return json.loads(data)
        except:
            try:
                return ast.literal_eval(data)
            except:
                return {"error": data}

    return data


# 🔥 Normalize structure (fix 0:, 1:)
def normalize_output(data):
    if not isinstance(data, dict):
        return data

    mcqs = data.get("mcqs", [])

    if isinstance(mcqs, dict):
        mcqs = list(mcqs.values())

    fixed_mcqs = []
    for q in mcqs:
        if isinstance(q, dict):

            options = q.get("options", [])
            if isinstance(options, dict):
                options = list(options.values())

            q["options"] = options
            fixed_mcqs.append(q)

    data["mcqs"] = fixed_mcqs
    return data


def run_pipeline(input_data):
    generator = GeneratorAgent()
    reviewer = ReviewerAgent()

    # 🔹 Step 1: Generate
    raw_output = generator.generate(input_data)
    parsed_output = normalize_output(safe_parse(raw_output))

    # 🔹 Step 2: Review
    raw_review = reviewer.review(parsed_output)
    parsed_review = safe_parse(raw_review)

    # Ensure review structure
    review = {
        "status": parsed_review.get("status", "fail"),
        "score": parsed_review.get("score", 0),
        "feedback": parsed_review.get("feedback", [])
    }

    refined_output = None

    # 🔹 Step 3: Refinement (safe)
    if review["status"] == "fail" and review["feedback"]:
        feedback_text = " ".join(review["feedback"])

        raw_refined = generator.generate(input_data, feedback=feedback_text)
        parsed_refined = normalize_output(safe_parse(raw_refined))

        refined_output = parsed_refined

    return {
        "initial_output": parsed_output,
        "review": review,
        "refined_output": refined_output
    }