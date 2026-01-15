import cv2
import matplotlib.pyplot as plt
import numpy as np 

#iamge loading 

img = cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-08-30 110953.jpg")

if img is None:
    print("Image not found")
else:
    print("Iamge loaded sucessfully")

#bgr to rgb
rgb_img = cv2.cvtColor(img , cv2.COLOR_BGR2RGB)

#to grayscale
gray_img=cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)

#Statics calculation
stats={
    "Mean":np.mean(gray_img),
    "Varince":np.var(gray_img),
    "standard devation":np.std(gray_img),
    "min":np.min(gray_img),
    "max":np.max(gray_img),
    "percentile(25)":np.percentile(gray_img ,25),
    "Median":np.median(gray_img),
    "percentile_75":np.percentile(gray_img , 75)

}
#numpy stats
print("\n.........numpy.....report")
for key , value in stats.items():
    print(f"Key:20s:{value:3f}")

#channel wise stats
channels =['Red','Green','Blue']
channel_data =cv2.split(rgb_img)
#channel wise data report 
print("\n=======Channel wise report==")
for name , ch in zip(channels,channel_data):
    print(f"Mean :{np.mean(ch):.3f}")
    print(f"std_dev :{np.std(ch):.3f}")
    print(f"var_:{np.var(ch):.3f}")
#visulize the imag
plt.figure(figsize=(30,6))

plt.subplot(1,2,1)
plt.imshow(rgb_img)
plt.title("original img")


plt.subplot(1,2,2)
plt.imshow(gray_img , cmap="gray")
plt.title("gray img")
plt.axis("off")
plt.show()

