import cv2
import matplotlib.pyplot as plt 
import numpy as np


#image loading 
image = cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-08-30 110953.jpg")

if image is None:
    print("image is not found")
else:
    print("image loaded sucessfully")
#Bgr to rgb 
rgb_image=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#cv2 bgr image to gray img 
gray_image = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)

#acessig the pixel value
print(gray_image[100, 150])
print(gray_image.min(),gray_image.max())

#acessing the pixel value of rgb image
print(rgb_image[100,159])
print(rgb_image.min(),rgb_image.max())

#normalize the gray scale image 
normalized = gray_image/255

print(normalized.min())
print(normalized.max())
print(normalized.dtype)

#normalizing the rgb image

normalized_rgb=(rgb_image/255.0)

print(normalized_rgb.min())
print(normalized_rgb.max())
print(normalized_rgb.dtype)


#plot9ing

plt.figure(figsize=(10,5))

plt.subplot(1,4,1)
plt.imshow(rgb_image)
plt.title("Original image")
plt.axis("off")


plt.subplot(1,4,2)
plt.imshow(gray_image ,cmap="gray")
plt.title("Grayscale image")
plt.axis("off")


plt.subplot(1,4,3)
plt.imshow(normalized ,cmap="gray")
plt.title("Normalized gray image")
plt.axis("off")

plt.subplot(1,4,4)
plt.imshow(normalized_rgb )
plt.title("RGB Normalized")
plt.axis("off")

plt.show()
