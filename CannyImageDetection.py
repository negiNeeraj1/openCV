import cv2

img=cv2.imread('anime.webp', cv2.IMREAD_GRAYSCALE)

canny=cv2.Canny(img, 100, 200)
if img is not None:
    cv2.imshow('Original Image', img)
    cv2.imshow('Canny Image', canny)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
else:
    print("Image not loaded successfully.")