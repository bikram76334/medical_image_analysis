import cv2
import numpy as np
from matplotlib import pyplot as plt
 
image_path =r"C:\Users\Bikky\Pictures\Screenshot 2025-11-14 041616.jpg"
image=cv2.imread(image_path)

if image is None:
    print("Error: image not found!!")
    exit()


#function for pipelines in medical field as a reusable fuction
def image_info(img):
    h ,w , c = img.shape
    print(f"image height:{h}")
    print(f"image width:{w}")
    print(f"image channels:{c}")
#function call
image_info(image)
#converting the bgr image load by opencv in RGB (critcal)
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)#never to skip ,color wrong other wise

#display the image
plt.imshow(image_rgb)
plt.title("Original Image")
plt.axis("off")
plt.show()

#modify the image brightness
bright_image =image + 40
bright_image =np.clip(bright_image,0,255)
#svaing the processed image
cv2.imwrite("bright_output.jpg",bright_image)
print("Image saved sucessfully,harkey!!")
