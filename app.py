import streamlit as st
from pipeline import run_pipeline
import json
import ast

st.set_page_config(page_title="AI Agent System", layout="wide")

st.title("🤖 AI Agent Learning System")
st.markdown("Generate and evaluate educational content using AI agents")

# ✅ Grade selector (1 to 12)
grade = st.selectbox("Select Grade", list(range(1, 13)))

# Topic input
topic = st.text_input("Enter Topic", "Types of angles")


# 🔥 FORCE PARSE (handles string → dict)
def force_parse(data):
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


# 🔥 NORMALIZE STRUCTURE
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


# 🔥 PRETTY DISPLAY (FINAL FIX)
def display_content(data):
    st.markdown("### 📖 Explanation")
    st.write(data.get("explanation", ""))

    st.markdown("### 📝 MCQs")

    for i, q in enumerate(data.get("mcqs", []), 1):
        st.markdown(f"**Q{i}. {q.get('question', '')}**")

        for opt in q.get("options", []):
            st.write(f"- {opt}")

        st.write(f"✅ Answer: {q.get('answer', '')}")
        st.markdown("---")


# 🚀 Run button
if st.button("Run Agents 🚀"):

    with st.spinner("Running AI Agents..."):
        result = run_pipeline({
            "grade": grade,
            "topic": topic
        })

    st.divider()

    col1, col2 = st.columns(2)

    # 📘 Generator Output
    with col1:
        st.subheader("📘 Generator Output")

        parsed = force_parse(result["initial_output"])

        if "error" in parsed:
            st.error("⚠️ Failed to parse Generator output")
            st.code(parsed["error"])
        else:
            clean_data = normalize_output(parsed)
            display_content(clean_data)

    # 🧠 Reviewer Feedback
    with col2:
        st.subheader("🧠 Reviewer Feedback")

        review = force_parse(result["review"])

        if review.get("status") == "pass":
            st.success(f"✅ Passed | Score: {review.get('score', 0)}/10")
        else:
            st.error(f"❌ Failed | Score: {review.get('score', 0)}/10")

        st.json(review)

    # ✨ Refined Output
    if result["refined_output"]:
        st.divider()
        st.subheader("✨ Refined Output")

        parsed_refined = force_parse(result["refined_output"])
        clean_refined = normalize_output(parsed_refined)

        display_content(clean_refined)

    else:
        st.success("No refinement needed ✅")