import streamlit as st
from google import genai
from hindsight_client import Hindsight

st.set_page_config(page_title="MindMatrix AI")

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
        st.warning("Please enter business name and target audience.")

    else:
        try:
            gemini = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            hindsight = Hindsight(
                base_url="https://api.hindsight.ai",
                api_key=st.secrets["HINDSIGHT_API_KEY"]
            )

            bank_id = st.secrets["HINDSIGHT_BANK_ID"]

            memory_context = ""

            try:
                memory_result = hindsight.recall(
                    bank_id=bank_id,
                    query=f"Previous preferences and social media content for {business}"
                )

                memory_context = "\n".join(
                    memory.text for memory in memory_result.results
                )

            except Exception as memory_error:
                st.warning(f"Memory recall issue: {memory_error}")

            prompt = f"""
            You are a professional social media marketing assistant.

            Create an engaging social media post.

            Business Name: {business}
            Category: {category}
            Target Audience: {audience}
            Business Goal: {goal}
            Platform: {platform}

            Previous Business Memories:
            {memory_context}

            Use previous memories when relevant.

            Include:
            1. Attractive caption
            2. Relevant hashtags
            3. Call to action
            """

            with st.spinner("Generating content..."):
                response = gemini.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            if response.text:
                st.success("Content generated successfully!")
                st.subheader("Generated Social Media Content")
                st.write(response.text)

                try:
                    hindsight.retain(
                        bank_id=bank_id,
                        content=f"""
                        Business: {business}
                        Category: {category}
                        Target Audience: {audience}
                        Goal: {goal}
                        Platform: {platform}
                        Generated Content: {response.text}
                        """
                    )

                    st.success("Business details saved to memory!")

                except Exception as memory_error:
                    st.warning(f"Memory save issue: {memory_error}")

            else:
                st.warning("No content was returned. Try again.")

            hindsight.close()

        except Exception as e:
            st.error(f"Error: {e}")