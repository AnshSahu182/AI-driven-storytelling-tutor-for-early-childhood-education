import streamlit as st
import json
import google.generativeai as genai

# --- API Key Configuration ---
# IMPORTANT: Replace "YOUR_ACTUAL_GEMINI_API_KEY" with your actual key.
# For security, consider using Streamlit's secrets management or environment variables
# instead of hardcoding it directly in your script for production applications.
# Example: st.secrets["GEMINI_API_KEY"] if using Streamlit secrets.
API_KEY = "AIzaSyB0-zoKv-R4yB0r45ypHGM71NMYqiwJeXE" # Use your valid API key here
genai.configure(api_key=API_KEY)

# --- Gemini Model Configuration ---
# Use the genai library to get the model
model = genai.GenerativeModel('gemini-2.0-flash')

def generate_story(prompt, age_band="4", style="storybook-soft"):
    # Construct the content for the model
    full_prompt = f"Write a short story for children. Age: {age_band}, Style: {style}, Prompt: {prompt}"

    try:
        # Use the generate_content method from the genai library
        response = model.generate_content(full_prompt)
        # The response object directly contains the text
        return response.text
    except Exception as e:
        return f"Error generating story: {e}"

# --- Streamlit UI ---
st.title("AI Storyteller for Kids")

prompt = st.text_input("Story Prompt:")
age = st.text_input("Age Band:", "4")
style = st.text_input("Style:", "storybook-soft")

if st.button("Generate Story"):
    if prompt:
        with st.spinner("Generating your story..."):
            story = generate_story(prompt, age, style)
        st.subheader("Generated Story:")
        st.write(story)

        # Optional: Generate an image for the story
        st.subheader("Story Illustration:")
        st.write("Here's an illustration based on your story!")
        # You could send a prompt to the image generation model here
        # For example, summarize the story and ask for an image.
        # For now, let's just create a generic illustration.
        
        # Example: Requesting an image based on the prompt
        image_prompt = f"A whimsical illustration for a children's story about: {prompt}, in a {style} style."
        st.image(f"https://source.unsplash.com/featured/?{image_prompt.replace(' ', '%20')}", caption="Story Illustration (Placeholder)")

        # Save story to text file
        try:
            with open("story.txt", "w", encoding="utf-8") as f:
                f.write(story)
            st.success("Story saved to story.txt")
        except IOError as e:
            st.error(f"Could not save story to file: {e}")
    else:
        st.error("Please enter a story prompt!")