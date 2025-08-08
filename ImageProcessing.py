import cv2
import numpy as np

img = cv2.imread('anime.webp', cv2.IMREAD_GRAYSCALE)


# 1. Binary Thresholding
# Converts image pixels to 255 if >127, else 0
_, binary_thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# 2. Adaptive Thresholding
# Calculates thresholds for small regions, useful with variable lighting
adaptive_thresh = cv2.adaptiveThreshold(
    img, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY, 11, 2
)

# 3. Canny Edge Detection
# Detects edges using gradients; 100 and 200 are min and max thresholds 
edges = cv2.Canny(img, 100, 200)

# 4. Bitwise Operations
# Combine above results for mask creation/segmenting regions:
bitwise_and = cv2.bitwise_and(binary_thresh, adaptive_thresh)  # Logical AND
bitwise_or = cv2.bitwise_or(binary_thresh, adaptive_thresh)    # Logical OR
bitwise_not = cv2.bitwise_not(binary_thresh)                   # Logical NOT

# Display all results for visualization and comparison
cv2.imshow('Original Grayscale', img)
cv2.imshow('Binary Threshold', binary_thresh)
cv2.imshow('Adaptive Threshold', adaptive_thresh)
cv2.imshow('Canny Edges', edges)
cv2.imshow('Bitwise AND', bitwise_and)
cv2.imshow('Bitwise OR', bitwise_or)
cv2.imshow('Bitwise NOT', bitwise_not)
cv2.waitKey(0)
cv2.destroyAllWindows()
