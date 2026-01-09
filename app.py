import streamlit as st
import requests
from PIL import Image
import io
import base64

def set_bg(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(255,255,255,0.5), rgba(255,255,255,0.5)),
            url("data:image/png;base64,{encoded}");
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg("bg.jpg")


st.set_page_config(page_title="Plant Disease Predictor", layout="centered")
st.title("🌿 Plant Disease Predictor")
st.write(f"****Upload a leaf image and choose the model (Potato or Tomato).****")


# --- Select Model ---
model_choice = st.selectbox(f"**Select Model**",["Potato","Tomato"] )

# --- Upload Image ---
uploaded_file = st.file_uploader(f"**Upload Leaf Image**")


# --- Predict Button ---
if st.button("Predict"):
    if uploaded_file is None:
        st.warning("Please upload an image first!")
    else:
        # Convert uploaded file to bytes
        img_bytes = uploaded_file.getvalue()

        files = {"file":(img_bytes)}
        data ={"model":model_choice}

        with st.spinner("Predicting..."):
            try:
                response = requests.post(
                    "http://localhost:8000/predict",
                    files=files,
                    data=data
                )
                result = response.json()
            except Exception as e:
                st.error(f"Error: {e}")
                st.stop()

        if "error" in result:
            st.error(result["error"])
        else:
            with st.container(border=True):
                st.success(f"##### Prediction Completed!")
                st.write(f"##### Selected Model: **{result['selected_model']}**")
                st.write(f"##### Predicted Class: **{result['class']}**")
                st.write(f"##### Confidence: **{result['confidence']}**")

                img = Image.open(io.BytesIO(img_bytes))
                st.image(img,caption="Uploaded Image")
