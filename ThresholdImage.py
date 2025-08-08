import cv2

image=cv2.imread('thresholdImage.webp')

#controlling the height and width of the image
image = cv2.resize(image, (400, 400))
if image is not None:
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply binary thresholding
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Display the original and thresholded images
    cv2.imshow('Original Image', image)
    cv2.imshow('Thresholded Image', thresh)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
else:
    print("Image not loaded successfully.")     


