import cv2
image=cv2.imread('imageYuvi.jpg')
if image is not None:
    height,width,channels=image.shape
    print(f"Image dimensions: height={height},width={width},channels={channels}")
else:
    print("Image not loaded succesfully")