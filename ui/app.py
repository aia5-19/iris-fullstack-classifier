import os

import requests
import streamlit as st

from theme import apply_theme

# Inside Docker Compose the API is reached through the service name, not localhost.
API_URL = os.getenv("API_URL", "http://api:8000")

SPECIES_EMOJI = {"setosa": "🌸", "versicolor": "🌺", "virginica": "💜"}

st.set_page_config(page_title="Iris Classifier", page_icon="🌸", layout="centered")
apply_theme()

st.title("🌸 Iris Classifier")
st.write("Enter the four flower measurements (in cm) and discover the iris species.")

if "history" not in st.session_state:
    st.session_state.history = []

with st.form("iris_form"):
    c1, c2 = st.columns(2)
    sepal_length = c1.number_input("Sepal length (cm)", 0.1, 15.0, 5.1, 0.1)
    sepal_width = c2.number_input("Sepal width (cm)", 0.1, 15.0, 3.5, 0.1)
    petal_length = c1.number_input("Petal length (cm)", 0.1, 15.0, 1.4, 0.1)
    petal_width = c2.number_input("Petal width (cm)", 0.1, 15.0, 0.2, 0.1)
    submitted = st.form_submit_button("Predict")

if submitted:
    features = [sepal_length, sepal_width, petal_length, petal_width]
    try:
        response = requests.post(
            f"{API_URL}/predict", json={"feature_array": features}, timeout=10
        )
        response.raise_for_status()
        prediction = response.json()["prediction"]
        # The API's key is "class_id " (with a trailing space), so read it tolerantly.
        class_id = prediction.get("class_id ", prediction.get("class_id"))
        class_name = prediction["class_name"]

        st.markdown(
            f"""
<div class="result-card">
  <div class="result-emoji">{SPECIES_EMOJI.get(class_name, "🌼")}</div>
  <div>
    <div class="result-label">Predicted species</div>
    <div class="result-name">Iris {class_name}</div>
    <div class="result-id">Class ID: {class_id}</div>
  </div>
</div>
""",
            unsafe_allow_html=True,
        )
        st.session_state.history.insert(
            0,
            {
                "sepal length": sepal_length,
                "sepal width": sepal_width,
                "petal length": petal_length,
                "petal width": petal_width,
                "species": class_name,
            },
        )
    except requests.RequestException as e:
        st.error(f"Could not get a prediction from the API: {e}")

if st.session_state.history:
    st.subheader("This session")
    st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
