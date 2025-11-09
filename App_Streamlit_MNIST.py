# Going to learn about this later
# import streamlit as st 
# from PIL import Image, ImageOps
# import numpy as np
# import tensorflow as tf

# st.title("🧠 MNIST Digit Classifier Demo")

# @st.cache_resource
# def load_model():
#     return tf.keras.models.load_model("mnist_cnn_model")

# model = load_model()

# uploaded_file = st.file_uploader("Upload a digit image (28x28)", type=["png", "jpg", "jpeg"])

# if uploaded_file:
#     image = Image.open(uploaded_file).convert("L")
#     st.image(image, caption="Uploaded Image")
#     image = ImageOps.invert(image.resize((28,28)))
#     img_arr = np.array(image).astype("float32") / 255.0
#     img_arr = img_arr.reshape(1, 28, 28, 1)
#     pred = np.argmax(model.predict(img_arr))
#     st.success(f"Predicted digit: {pred}")
# else:
#     st.info("Upload an image to test the model.")
