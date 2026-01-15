import numpy as np
import cv2
import matplotlib.pyplot as plt

# loading image
image=cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-11-14 041616.jpg")

#converting image to grayscale

gray= cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

print("the grayscale of image", gray.shape)
print("type",type(gray))
print("dimession",gray.dtype)

plt.figure()
plt.imshow(gray, cmap="gray")
plt.title("Grayscale2d image")
plt.axis("off")
plt.show()
