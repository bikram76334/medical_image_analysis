import numpy as np
import cv2


#image loading (image-> matrix arry)
image_path = r"C:\Users\Bikky\Pictures\Screenshot 2025-11-14 041616.jpg"
image=cv2.imread(image_path)


if image is None:
    print("Error: Image not found")
else:
    print("Image loaded sucessfully!!")

#checking the image converted to matrix form 

print("Image shape",image.shape)
print("Data tytype", image.dtype)
print("Dimesssion",image.ndim)
print("image tpye",type(image))


#Acessing the single pixel
pixel = image[100,200]
print("Pixel(BGR)",pixel)

#acessing the channel

blue =image[:,:,0]
green =image[:,:,1]
red =image[:,:,2]

print("Blue shape channnel",blue.shape)
print("Red shape channel",red.shape)