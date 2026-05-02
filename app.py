import streamlit as st
from PIL import Image
import filters
import utils

st.set_page_config(page_title="Image Editor", page_icon=" ")

st.title("My Image Editor")

# sidebar
st.sidebar.title("Filters")

blur_val = st.sidebar.slider("Blur", 1, 51, 1, step=2)
sharp_val = st.sidebar.slider("Sharpness", 0.0, 3.0, 0.0)

bright_val = st.sidebar.slider("Brightness", -100, 100, 0)
contrast_val = st.sidebar.slider("Contrast", 0.5, 3.0, 1.0)

edge_on = st.sidebar.checkbox("Edge Detection")
t1 = st.sidebar.slider("Threshold 1", 0, 255, 100)
t2 = st.sidebar.slider("Threshold 2", 0, 255, 200)

gray_on = st.sidebar.checkbox("Grayscale")

file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if file is not None:
    img = Image.open(file)

    cv_img = utils.pil_to_cv(img)

    result = cv_img.copy()

    result = filters.blur_image(result, blur_val)
    result = filters.sharpen_image(result, sharp_val)
    result = filters.adjust_bc(result, contrast_val, bright_val)

    if gray_on:
        result = filters.to_gray(result)

    if edge_on:
        result = filters.detect_edges(result, t1, t2)

    col1, col2 = st.columns(2)

    with col1:
        st.image(img, caption="Original")

    with col2:
        st.image(utils.cv_to_pil(result), caption="Edited")

    data = utils.img_to_bytes(result)
    st.download_button("Download Image", data, file_name="edited.png")