import streamlit as st
from google import genai

st.set_page_config(
    page_title="MindMatrix AI"
)

st.title("MindMatrix AI")
st.subheader("Your Memory-Powered Social Media Assistant")

st.write("Welcome to MindMatrix AI!")

business = st.text_input("Enter your business name")

category = st.selectbox(
    "Choose your business category",
    ["Clothing", "Food", "Education", "Technology", "Other"]
)

audience = st.text_input("Who is your target audience?")

goal = st.selectbox(
    "What is your business goal?",
    [
        "Increase Sales",
        "Grow Followers",
        "Improve Engagement",
        "Promote New Products",
        "Build Brand Awareness"
    ]
)

st.divider()

st.subheader("AI Content Generator")

platform = st.selectbox(
    "Choose social media platform",
    ["Instagram", "Facebook", "LinkedIn"]
)

if st.button("Generate Social Media Content"):

    if not business.strip() or not audience.strip():
        st.warning(
            "Please enter business name and target audience."
        )

    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]

            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are a professional social media marketing assistant.

            Create an engaging social media post.

            Business Name: {business}
            Category: {category}
            Target Audience: {audience}
            Business Goal: {goal}
            Platform: {platform}

            Include:
            1. Attractive caption
            2. Relevant hashtags
            3. Call to action

            Make the content suitable for the target audience.
            """

            with st.spinner("Generating content..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            if response.text:
                st.success("Content generated successfully!")
                st.subheader("Generated Social Media Content")
                st.write(response.text)
            else:
                st.warning("No content was returned. Try again.")

        except Exception as e:
            st.error(f"Error: {e}")