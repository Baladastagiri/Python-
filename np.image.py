import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
import requests
from io import BytesIO  


def load_image_from_url(url):
    response=requests.get(url)
    return Image.open(BytesIO(response.content))

Peacock_Url="https://tse4.mm.bing.net/th/id/OIP.aTEZCSArDIMjZtQSLJ9VyAHaEo?pid=Api&P=0&h=180"
#Peacock_Url=load_image_from_url(peacock_Url)

Peacock = load_image_from_url(Peacock_Url)


# display an original image
plt.figure(figsize=(6,4))
plt.imshow(Peacock)
plt.title('Peacock')
plt.axis( 'off')
plt.show()


