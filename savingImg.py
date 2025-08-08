import cv2
image=cv2.imread('imageYuvi.jpg')
if image is not None:
   success= cv2.imwrite('output.jpg',image)
   if success:
       print("Image saved successfully.")
   else:
       print("Failed to save the image.")
   
else:
    print("Image not loaded successfully.")
