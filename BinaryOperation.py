import cv2
import numpy as np

# Create blank images
img1 = np.zeros((400, 400, 3), dtype=np.uint8)
img2 = np.zeros((400, 400, 3), dtype=np.uint8)
img3 = np.zeros((400, 400, 3), dtype=np.uint8)

# Draw a filled rectangle (white)
img1 = cv2.rectangle(img1, (50, 50), (200, 150), (255, 255, 255), -1)  # -1 means filled

# Create white background for circle
img3.fill(255)  # Fill with white
# Draw a filled black circle
cv2.circle(img3, (200, 200), 100, (0, 0, 0), -1)  # -1 means filled

# Binary operations
img_and = cv2.bitwise_and(img1, img3)
img_or = cv2.bitwise_or(img1, img3)
img_not = cv2.bitwise_not(img1)

cv2.imshow('rectangle', img1)
cv2.imshow('circle', img3)
cv2.imshow('AND Operation', img_and)
cv2.imshow('OR Operation', img_or)
cv2.imshow('NOT Operation', img_not)
cv2.waitKey(0)
cv2.destroyAllWindows()
