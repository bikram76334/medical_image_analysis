import cv2
import numpy as np
from matplotlib import pyplot as plt

# image loading 
img= cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-08-30 110953.jpg")
 
if img is None:
    print("Image is not founded")
else:
    print("image loaded sucessfully")

#convertimg image to bgr to rgb
rgb_img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

#BGR TP GRAYSCALE
gray_img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

#Statical function
stats={
    "Mean":np.mean(gray_img),
    "Varince":np.var(gray_img),
    "Std_devation":np.std(gray_img),
    "Median":np.median(gray_img),
    "maximum":np.max(gray_img),
    "minimum":np.min(gray_img),
    "Percentile_25":np.percentile(gray_img,25),
    "percentile_50":np.percentile(gray_img,50)
}
#Printing the stats report
print("\n=====Stats Report====")
for key , values in  stats.items():
    print(f"key:20s:{values:3f}")
#channel wise stats(color image)
channels=["Red","green","blue"]
channel_data=cv2.split(rgb_img)

#printing channel wise data
print("===========Channel wise data=========")
for name , ch in zip(channels, channel_data):
    print(f"mean:{np.mean(ch):3f}")
    print(f"std_dev:{np.std(ch):3f}")
    print(f"Varince:{np.var(ch):3f}")
    print(f"Median:{np.median(ch):3f}")

#visulize the image
plt.figure(figsize=(10,4))

plt.subplot(1,3,1)
plt.imshow(img)
plt.title("cv2 BGR image")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(rgb_img )
plt.title("Color image")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(gray_img , cmap="gray")
plt.title("Gray image")
plt.axis("off")

plt.show()
