
# Sakhi Career Mentor - Streamlit Demo (Hackathon-ready)

This is a lightweight, deployable Streamlit project demonstrating the core features of **Sakhi Career Mentor**:
- Resume upload and simple NLP parsing (rule-based)
- Skill gap detection (keyword matching)
- Personalized Skill-Bridge recommendations (rule-based)
- Job matching (sample dataset)
- Confidence-building chatbot (canned responses)
- Simple dashboard and downloadable report (PDF placeholder)

## How to run locally
1. Create a virtual environment (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux / macOS
   venv\Scripts\activate   # Windows
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes
- This demo uses simple, explainable, rule-based logic to simulate AI-driven features so it runs without heavy ML models.
- You can replace the rule-based modules with real ML/NLP models later.
