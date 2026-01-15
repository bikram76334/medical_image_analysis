import cv2
import numpy as np

# ================================
# LOAD IMAGE (NUMPY MATRIX)
# ================================
img = cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-11-14 041616.jpg")

if img is None:
    raise ValueError("Image not found!")

print("Image shape:", img.shape)

# ================================
# 1️⃣ SCALAR BROADCASTING
# ================================
# Increase brightness
bright = img + 40
bright = np.clip(bright, 0, 255).astype(np.uint8)

print("Scalar broadcasting done")

# ================================
# 2️⃣ SCALAR BROADCASTING (NORMALIZATION)
# ================================
normalized = img / 255.0

print("Normalized min:", normalized.min())
print("Normalized max:", normalized.max())

# ================================
# 3️⃣ CHANNEL-WISE BROADCASTING
# ================================
mean = np.array([100, 120, 130])   # B, G, R

centered = img - mean
centered = np.clip(centered, 0, 255).astype(np.uint8)

print("Channel-wise broadcasting done")

# ================================
# 4️⃣ SINGLE-CHANNEL BROADCASTING
# ================================
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply scalar to entire matrix
gray_bright = gray + 30
gray_bright = np.clip(gray_bright, 0, 255)

print("Grayscale broadcasting done")
