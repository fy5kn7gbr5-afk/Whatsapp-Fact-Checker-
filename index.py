import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="WhatsApp Forward Checker",
    page_icon="🔍",
    initial_sidebar_state="expanded"
)

st.title("🔍 WhatsApp Forward & Fake News Detector")
st.write("Paste a suspicious message OR upload a WhatsApp screenshot to check for red flags.")

# Sidebar Settings (Your secret key stays 100% hidden on the server!)
st.sidebar.header("⚙️ Settings")
language = st.sidebar.selectbox("Explain results in:", ["English", "Kannada", "Hindi"])

# Optional override box (stays completely blank!)
custom_key = st.sidebar.text_input("Optional: Use your own Gemini API Key", type="password")
api_key = custom_key if custom_key else st.secrets.get("GEMINI_API_KEY", "")

# Tabs for Text vs Screenshot
tab1, tab2 = st.tabs(["📝 Paste Text", "📸 Upload Screenshot"])

user_text = ""
uploaded_image = None

with tab1:
    sample_messages = {
        "Select a sample (optional)...": "",
        "Fake Free Laptop Scheme": "URGENT!! Govt of India is giving FREE Laptops to all PUC & Degree students under Digital India 2026! Register before midnight at bit.ly/free-gov-laptop-2026. Forward to 10 WhatsApp groups to activate!!",
        "Fake Health Cure": "Doctors shocked! Drinking boiled papaya leaf with baking soda cures dengue in 4 hours guaranteed. Big Pharma hides this secret. Share with everyone you love!"
    }
    selected_sample = st.selectbox("Try a sample forward:", list(sample_messages.keys()))
    user_text = st.text_area(
        "Paste the WhatsApp message here:",
        value=sample_messages[selected_sample],
        height=140
    )

with tab2:
    uploaded_file = st.file_uploader(
        "Upload a screenshot of a WhatsApp forward",
        type=["png", "jpg", "jpeg"]
    )
    if uploaded_file:
        uploaded_image = Image.open(uploaded_file)
        st.image(uploaded_image, caption="Uploaded Screenshot", width=300)

# Analyze Button
if st.button("Check Message", type="primary"):
    if not api_key:
        st.error("API key is missing. Please check Streamlit Secrets or enter a key in the sidebar.")
    elif not user_text.strip() and uploaded_image is None:
        st.warning("Please paste a message or upload a screenshot first.")
    else:
        with st.spinner("Analyzing message for red flags..."):
            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are a careful fact-checking assistant helping Indian families spot WhatsApp misinformation.
            Analyze the provided text or screenshot and respond in {language} using clear, simple bullet points:

            1. **Risk Level:** Choose one (High Risk / Likely Fake, Needs Verification, or Appears Reliable).
            2. **Red Flags Found:** Point out urgency traps, suspicious links, emotional manipulation, or missing official sources.
            3. **How to Verify:** Give 2 specific steps or official websites to check the claim.
            4. **Safe Reply to Forward:** Write a short, polite 2-sentence reply the user can paste back into their WhatsApp group.
            """

            contents = [prompt, uploaded_image] if uploaded_image else [prompt, user_text]

            models_to_try = ["gemini-3.5-flash-lite", "gemini-3-flash-preview", "gemini-2.5-flash-lite"]
            response = None
            last_error = ""

            for model_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=contents
                    )
                    break
                except Exception as e:
                    last_error = str(e)
                    continue

            if response and response.text:
                st.success("Analysis Complete!")
                st.markdown(response.text)
            else:
                st.warning("AI servers are experiencing high demand right now. Please wait 10 seconds and click 'Check Message' again.")
                with st.expander("See technical details"):
                    st.code(last_error)
