import cv2
import matplotlib.pyplot as plt
import numpy as np

# image load

img = cv2.imread(r"C:\Users\Bikky\Pictures\Screenshot 2025-08-30 110953.jpg")

if img is None:
    print("The image not found")
else:
    print("The is uploaded sucessfully!!")
#bgr to rgb
rgb_img = cv2.cvtColor(img , cv2.COLOR_BGR2RGB)
print("The rbg image is", rgb_img.shape)

#ploting
plt.imshow(rgb_img)
plt.axis("off")
plt.title("RBG image")
plt.show()

#gray converting
gray = cv2.cvtColor(rgb_img ,cv2.COLOR_RGB2GRAY)
print("the gray level image ", gray.shape)

#ploting grey level image
plt.figure()
plt.imshow(gray, cmap="gray")
plt.title("The gray level image")
plt.axis("off")
plt.show()
# transpose
gray_T= gray.T
plt.figure()
plt.imshow(gray_T, cmap="gray")
plt.title("Transpose")
plt.axis("off")
plt.show()
#adding birghtness
bright_img = gray + 40
bight_img = np.clip(gray ,0 ,255)

#ploting brightness img
plt.figure()
plt.imshow(bright_img, cmap="gray")
plt.title("The gray level image with brightness")
plt.axis("off")
plt.show()
#matrix multiplcation or contrsast
contrast = gray*1.5
contrast = np.clip(gray , 0 , 255)
plt.figure()
plt.imshow(contrast, cmap="gray")
plt.title("The gray level image with contrast")
plt.axis("off")
plt.show()
#darking
dark_img = gray - 40
dark_img = np.clip(gray ,0 ,255)

#ploting darkness img
plt.figure()
plt.imshow(dark_img, cmap="gray")
plt.title("The gray level image with bdarkness")
plt.axis("off")
plt.show()

#channel wise operation
b, g, r = cv2.split(rgb_img)

b_new = np.clip(b + 30, 0, 255)
g_new = np.clip(g + 10, 0, 255)
r_new = np.clip(r - 20, 0, 255)

color_modified = cv2.merge([b_new, g_new, r_new])

plt.figure()
plt.imshow(color_modified)
plt.title("Channel-wise Matrix Operations")
plt.axis("off")
plt.show()


# IMAGE DIFFERENCE (MATRIX − MATRIX)

difference = np.abs(gray.astype(np.int16) - dark_img.astype(np.int16))

plt.figure()
plt.imshow(difference, cmap="gray")
plt.title("Image Difference (Matrix − Matrix)")
plt.axis("off")
plt.show()

print("Day 3: Linear Algebra & Pixel Math Completed")
