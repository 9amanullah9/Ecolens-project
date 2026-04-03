import streamlit as st
import numpy as np
import os
from PIL import Image
import gdown
import keras

st.set_page_config(page_title="EcoLens", page_icon="♻️")

MODEL_PATH = "ecolens_best.keras"
FILE_ID = "1iOEk2272fsmZSioBUzdJ0SzdlGZQC1rC"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        with st.spinner("Downloading model..."):
            gdown.download(id=FILE_ID, output=MODEL_PATH, quiet=False, fuzzy=True)
    return keras.models.load_model(MODEL_PATH)

def predict(image, model):
    img = image.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    prediction = model.predict(img_array)[0][0]
    return prediction

RECYCLABLE_TIPS = [
    "🧴 Clean the item before recycling to avoid contamination.",
    "📦 Flatten cardboard boxes to save space in recycling bins.",
    "🔄 Check local recycling guidelines — not all plastics are accepted.",
    "🛍️ Reuse bags and containers as many times as possible before recycling.",
    "♻️ Separate different materials (glass, plastic, paper) for better recycling.",
]

ORGANIC_TIPS = [
    "🌱 Consider composting organic waste to create natural fertilizer.",
    "🍂 Fruit and vegetable peels are great for compost piles.",
    "🪣 Use a separate bin for organic waste at home.",
    "🌍 Composting reduces methane emissions from landfills.",
    "💧 Avoid mixing organic waste with recyclables — it contaminates both.",
]

# UI
st.title("♻️ EcoLens")
st.write("Upload an image to classify waste as **Recyclable** or **Organic**.")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, use_container_width=True)

    model = load_model()

    with st.spinner("Analyzing..."):
        score = predict(image, model)

    st.markdown("---")

    if score >= 0.5:
        st.success(f"♻️ Recyclable Waste ({score*100:.1f}% confidence)")
        st.markdown("### 💡 Recycling Tips")
        for tip in RECYCLABLE_TIPS:
            st.markdown(tip)
    else:
        st.warning(f"🍃 Organic Waste ({(1-score)*100:.1f}% confidence)")
        st.markdown("### 💡 Composting Tips")
        for tip in ORGANIC_TIPS:
            st.markdown(tip)
