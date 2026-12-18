🔍 WhatsApp Forward & Fake News Detector

An AI-powered web application built with Python, Streamlit, and Google Gemini to help everyday users and Indian families verify suspicious WhatsApp forwards, viral rumors, and screenshots before sharing them.
🌐 Live Demo: streamlit.app

✨ Key Features

• 📝 Text & Screenshot Scanning: Paste suspicious text messages directly or upload screenshots of WhatsApp forwards using multimodal AI vision.
• 🗣️ Multilingual Explanations: Generates clear, easy-to-read fact-checks in English, Kannada, and Hindi so family members of all ages can understand the results.
• 🚩 Actionable Breakdown: Identifies the credibility risk level, highlights common manipulation tactics (urgency traps, fake URLs, missing official sources), and lists steps to verify claims.
• 💬 Ready-to-Share Replies: Creates a polite, 2-sentence fact-check response that users can copy and paste directly back into their WhatsApp groups.
• ⚡ Built-in Model Fallback: Automatically switches across backup Gemini models (gemini-3.5-flash-lite, gemini-3-flash-preview, gemini-2.5-flash-lite) during server traffic spikes.

🛠️ Tech Stack

• Frontend & Hosting: Streamlit & Streamlit Community Cloud
• AI Engine: Google GenAI SDK (google-genai)
• Image Processing: Pillow (PIL)
• Language: Python 3

🚀 How to Run Locally

1. Clone the repository:bash
git clone https://github.com
cd Whatsapp-Fact-Checker-
Use code with caution.
2. Create and activate a virtual environment:bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Use code with caution.
3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
4. Run the Streamlit app:bash
streamlit run index.py
Use code with caution.
(Enter a free Google Gemini API key from Google AI Studio in the sidebar when running locally.)

👤 Author

Built by a 1st PUC Student at Soundarya Composite PU College, Bengaluru, India.
