import cv2
image=cv2.imread('imageYuvi.jpg')
if image is not None:
    cv2.imshow('Image of gullu',image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded successfully.")
