import cv2
import numpy as np

# ================================
# LOAD IMAGE (NUMPY MATRIX)
# ================================

img = cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-11-14 041616.jpg")

if img is None:
    raise ValueError("Image not found!")

print("Original shape:", img.shape)
print("Dimensions:", img.ndim)

# ================================
# RESHAPING OPERATIONS
# ================================

# 1️⃣ Flatten whole image into 1D vector
flat = img.reshape(-1)
print("Flattened shape:", flat.shape)

# 2️⃣ Image → ML format (row-wise)
ml_input = img.reshape(img.shape[0], -1)
print("ML input shape:", ml_input.shape)

# 3️⃣ Add batch dimension (Deep Learning input)
batch = img.reshape(1, img.shape[0], img.shape[1], img.shape[2])
print("Batch shape:", batch.shape)

# ================================
# GRAYSCALE RESHAPING (2D IMAGE)
# ================================
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

print("Gray shape:", gray.shape)

# Flatten grayscale image
gray_flat = gray.reshape(-1)
print("Gray flattened shape:", gray_flat.shape)

# Add batch dimension (DL)
gray_batch = gray.reshape(1, gray.shape[0], gray.shape[1])
print("Gray batch shape:", gray_batch.shape)
