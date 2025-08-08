import cv2
import numpy as np

# Read the image
img = cv2.imread('triangle.webp')
img=cv2.r
if img is not None:
    # Convert the image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply threshold to create binary image
    # Parameters: (source image, threshold value, max value, threshold method)
    ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Find contours
    # Parameters: (source image, contour retrieval mode, contour approximation method)
    # cv2.RETR_TREE: retrieves all contours and reconstructs the full hierarchy of nested contours
    # cv2.CHAIN_APPROX_SIMPLE: compresses horizontal, vertical, and diagonal segments, leaving only end points
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    # Show original image
    cv2.imshow('Original Image', img)
    
    # Draw contours
    # Parameters: (source image, contours list, contour index (-1 means all), color in BGR, thickness)
    cv2.drawContours(img, contours, -1, (0, 255, 0), 3)
    
    # Show image with contours
    cv2.imshow('Contours', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded successfully.")