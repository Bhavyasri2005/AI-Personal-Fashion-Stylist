import cv2
import numpy as np
from sklearn.cluster import KMeans

def detect_skin_tone(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (200, 200))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    pixels = img.reshape((-1, 3))

    kmeans = KMeans(n_clusters=3)
    kmeans.fit(pixels)

    dominant_color = kmeans.cluster_centers_[0]

    r, g, b = dominant_color

    if r > 200 and g > 180:
        return "Fair"
    elif r > 160 and g > 120: 
        return "Wheatish"
    else:
        return "Dusky"
