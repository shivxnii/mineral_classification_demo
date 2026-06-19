from __future__ import annotations

import tempfile
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
from PIL import Image

from mineral_classifier.config import load_config
from mineral_classifier.inference import load_model, predict, preprocess_image


@st.cache_resource(show_spinner=False)
def get_model(model_path: str):
    return load_model(model_path)


def build_confidence_chart(class_names: list[str], probabilities: list[float]) -> go.Figure:
    chart = go.Figure([go.Bar(x=class_names, y=probabilities)])
    chart.update_layout(
        title="Prediction Confidence",
        xaxis_title="Mineral Class",
        yaxis_title="Confidence",
        yaxis=dict(range=[0, 1]),
    )
    return chart


def main() -> None:
    config = load_config()
    st.set_page_config(page_title=config.title)

    st.title("Mineral Identification System")
    st.caption("Upload a mineral image to get the predicted class and confidence score.")

    uploaded_file = st.file_uploader(
        "Upload Mineral Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is None:
        st.info("Please upload a mineral image first.")
        return

    image = preprocess_image(Image.open(uploaded_file), config.image_size)
    st.image(image, caption="Uploaded Image")

    if st.button("Predict Mineral", type="primary"):
        with st.spinner("Processing..."):
            with tempfile.TemporaryDirectory() as temp_dir:
                temp_path = Path(temp_dir) / "input.jpg"
                image.save(temp_path)

                try:
                    model = get_model(str(config.model_path))
                    result = predict(model, temp_path)
                except Exception as exc:
                    st.error(f"Prediction failed: {exc}")
                    return

        st.success(
            f"Detected Mineral: **{result.predicted_class}** "
            f"({result.confidence:.2%} confidence)"
        )

        st.plotly_chart(
            build_confidence_chart(
                result.class_names,
                result.probabilities
            ),
            use_container_width=True,
        )

    st.caption("Mineral Detection Application © 2025")


if __name__ == "__main__":
    main()