from pathlib import Path
import joblib
import streamlit as st
ROOT = Path(__file__).resolve().parents[1]
model = joblib.load(ROOT / "models" / "spam_detection_model.pkl")
vectorizer = joblib.load(ROOT / "models" / "tfidf_vectorizer.pkl")
st.set_page_config(page_title="Spam Message Detector", page_icon="📩")
st.title("📩 Spam Message Detector")
st.write("Enter an SMS message and classify it as ham or spam.")
message = st.text_area("Message", placeholder="Example - Congratulations! You have won a prize...")
if st.button("Classify message", type="primary"):
    if not message.strip(): st.warning("Please enter a message.")
    else:
        features = vectorizer.transform([message]); prediction = int(model.predict(features)[0]); confidence = float(model.predict_proba(features)[0, prediction])
        (st.error if prediction else st.success)(f"Prediction - {'SPAM' if prediction else 'HAM'}")
        st.metric("Model confidence", f"{confidence:.1%}")
st.caption("Educational demonstration only. Treat unexpected links and requests with caution.")
