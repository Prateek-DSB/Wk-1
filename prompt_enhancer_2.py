import streamlit as st

# Page configuration
st.set_page_config(page_title="Prompt Enhancer", page_icon="📝", layout="centered")

# Title & Description
st.title("📝 Prompt Engineer — Structured Prompt Enhancer")
st.caption("Demo Mode: Generate structured prompts with Introduction, Body, and Conclusion.")

# Input fields
st.subheader("Step 1: Define Role, Context, Task (RCT)")
role = st.text_input("Role", value="a helpful assistant")
context = st.text_area("Context", value="Audience: busy professional; Goal: generate clear responses under 800 words")
task = st.text_area("Task", value="Rewrite my input into an easy-to-read English prompt with references")

st.subheader("Step 2: Paste Your Draft Prompt")
draft = st.text_area("Your draft prompt:", height=140)

# Generate button
if st.button("Enhance Prompt"):
    if not draft.strip():
        st.warning("Please enter a draft prompt.")
    else:
        # Introduction, Body, Conclusion structure
        instruction = (
            "Structure the response using the RCT framework:\n"
            "1) Write a clear **Introduction** (2-3 sentences)\n"
            "2) Expand into the **Body** with details and guidance\n"
            "3) Conclude with a **Conclusion** summarizing key points\n"
            "4) Keep output under 800 words\n"
            "5) Add a **References** section with at least 1-2 sources"
        )

        demo_output = (
            f"---\n"
            f"# Introduction\n"
            f"This task will be completed by {role}. The goal is to improve clarity, "
            f"brevity, and structure for the stated use case.\n\n"
            f"# Body\n"
            f"- Context: {context}\n"
            f"- Task: {task}\n"
            f"- User Draft: {draft}\n\n"
            f"The assistant should rewrite the above keeping the tone simple and the structure "
            f"organized into three sections: Introduction, Body, and Conclusion. "
            f"It must ensure the final output is under 800 words.\n\n"
            f"# Conclusion\n"
            f"The enhanced prompt will guide an AI to deliver clear, structured, and credible "
            f"results tailored to the user’s needs.\n\n"
            f"# References\n"
            f"- OpenAI. \"Best Practices for Prompt Engineering\" (2023)\n"
            f"- Streamlit Documentation (2024)\n"
            f"---"
        )

        # Display results
        st.success("Enhanced Prompt (Demo Mode)")
        st.code(instruction + "\n\n" + demo_output, language="markdown")

        st.info("💡 Demo mode shows a structured example. In live mode, AI would generate the enhanced full prompt.")
