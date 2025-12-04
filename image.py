import streamlit as st
import numpy as np
from PIL import Image
import requests
from io import BytesIO
import matplotlib.pyplot as plt

# Set Streamlit page configuration
st.set_page_config(page_title="Admin Image Processor", layout="wide")

# Title 
st.title("Arjun Image - Multi-Color Channel Visualizer")

# Load image from URL (no cache or use st.cache_resource for PIL objects)
@st.cache_data
def load_image():
    path = "file:///C:/Users/Admin/Pictures/Saved%20Pictures/Arjun.jpg"
    return Image.open(path).convert("RGB")

# Load and display image
try:
    arjun_np = load_image()
    st.image(arjun_np,caption="Original arjun Image", use_container_width=True)
except Exception as e:
    st.error(f"Error loading image: {e}")

# Convert to NumPy array
arjun_np = np.array(arjun_np)
print(arjun_np.shape)
R, G, B = arjun_np[:, :, 0], arjun_np[:, :, 1], arjun_np[:, :, 2]

# Create channel images
def isolate_channel(img_np, channel_index):
    out = np.zeros_like(img_np)
    out[:, :, channel_index] = img_np[:, :, channel_index]
    return out

red_img=np.zeros_like(arjun_np)
green_img=np.zeros_like(arjun_np)
blue_img=np.zeros_like(arjun_np)

# Display RGB channels
st.subheader("RGB Channel Visualization")
col1, col2, col3 = st.columns(3)

with col1:
    st.image(red_img,caption="Red Channel", use_container_width=True)
with col2:
    st.image(green_img,caption="Green Channel", use_container_width=True)
with col3:
    st.image(blue_img,caption="Blue Channel", use_container_width=True)

# Grayscale + Colormap
st.subheader("Colormapped Grayscale Image")

colormap = st.selectbox(
    "Choose a Matplotlib colormap",
    ["viridis", "plasma", "inferno", "magma", "cividis", "hot", "cool", "gray"])
arjun_gray_np =np.array(arjun_gray)
# Plot using matplotlib with colormap
fig, ax = plt.subplots(figsize=(6, 4))
ax.imshow(arjun_gray_np, cmap="viridis")
plt.axis("off")
st.pyplot(fig)
plt.show()