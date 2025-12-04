import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import requests
from io import BytesIO

def load_image_from_url(url):
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    # Ensure image is RGB (avoid palette or P modes)
    return img.convert("RGB")

elephant_url = "https://th.bing.com/th/id/R.3c7bc74e7179fe14516c98dc145b422c?rik=iCAGIwuh9Ugsmg&riu=http%3a%2f%2f1.bp.blogspot.com%2f-DP9nn_D3JWU%2fVUo-u7k_opI%2fAAAAAAAAsSo%2fPb2qVNvlAmM%2fs1600%2felephants-9a.jpg&ehk=LBQyBI%2bR0eDmUDUFTZgZelGd3Vas%2fKyeVgoJv9DXzpI%3d&risl=&pid=ImgRaw&r=0"
elephant = load_image_from_url(elephant_url).convert("RGB")
elephant = load_image_from_url(elephant_url)
elephant_np = np.array(elephant, dtype=np.uint8)  # ensure correct dtype

# Split RGB channels
R, G, B = elephant_np[:, :, 0], elephant_np[:, :, 1], elephant_np[:, :, 2]

# Create emphasized-channel images
red_img = np.zeros_like(elephant_np)
green_img = np.zeros_like(elephant_np)
blue_img = np.zeros_like(elephant_np)

red_img[:, :, 0] = R
green_img[:, :, 1] = G
blue_img[:, :, 2] = B

# Plot original + RGB emphasis
plt.figure(figsize=(12, 8))
titles = ["Original Image", "Red Channel Emphasis",
          "Green Channel Emphasis", "Blue Channel Emphasis"]
imgs = [elephant_np, red_img, green_img, blue_img]

for i, (img, title) in enumerate(zip(imgs, titles), start=1):
    plt.subplot(2, 2, i)
    plt.imshow(img)
    plt.title(title)
    plt.axis("off")

plt.tight_layout()
plt.show()

# Grayscale + colormap
elephant_gray = elephant.convert("L")
elephant_gray_np = np.array(elephant_gray, dtype=np.uint8)

plt.figure(figsize=(6, 5))
plt.imshow(elephant_gray_np, cmap="viridis")
plt.title("Colormapped Grayscale")
plt.axis("off")
plt.colorbar()
plt.show()
