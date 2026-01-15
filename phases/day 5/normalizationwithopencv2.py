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

#normalizataion(0-1) through opencv
nromalized =cv2.normalize(
    gray_image,
    None,
    alpha =0,
    beta=1,
    norm_type=cv2.NORM_MINMAX,
    dtype=cv2.CV_32F
)#plot9ing

plt.figure(figsize=(10,5))

plt.subplot(1,3,1)
plt.imshow(rgb_image)
plt.title("Original image")
plt.axis("off")


plt.subplot(1,3,2)
plt.imshow(gray_image ,cmap="gray")
plt.title("Grayscale image")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(nromalized,cmap="gray") 
plt.title("Normalized (0-1)Opencv image")
plt.axis("off")

plt.show()
normalized_gray_uint8 = (nromalized * 255).astype(np.uint8)
cv2.imwrite("normalized_gray.jpg", normalized_gray_uint8)

print("IMAGE succefiily saved",normalized_gray_uint8)