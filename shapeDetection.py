import cv2
import numpy as np

def detect_shape(path):
    img = cv2.imread(path)
    img = cv2.resize(img, (400, 400), interpolation=cv2.INTER_AREA)
    if img is None:
        print("Image not loaded successfully.")
        return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Find contours
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    # Find the largest contour by area
    if len(contours) > 0:
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Approximate the contour shape
        epsilon = 0.02 * cv2.arcLength(largest_contour, True)
        approx = cv2.approxPolyDP(largest_contour, epsilon, True)
        
        # Get the number of vertices
        vertices = len(approx)
        
        # Identify shape based on number of vertices
        if vertices == 3:
            shape_type = "Triangle"
        elif vertices == 4:
            # Check if it's a square or rectangle
            x,y,w,h = cv2.boundingRect(approx)
            aspect_ratio = float(w)/h
            if 0.95 <= aspect_ratio <= 1.05:
                shape_type = "Square"
            else:
                shape_type = "Rectangle"
        elif vertices == 5:
            shape_type = "Pentagon"
        elif vertices == 6:
            shape_type = "Hexagon"
        elif vertices > 6:
            shape_type = "Circle"
        else:
            shape_type = "Unknown"
            
        # Draw only the largest contour
        cv2.drawContours(img, [approx], -1, (0,255,0), 2)
        
        # Add text label
        x,y,w,h = cv2.boundingRect(approx)
        cv2.putText(img, shape_type, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)
        
        print(f"Detected shape: {shape_type}")
    
    # Show original image with detected shape
    cv2.imshow('Shape Detection', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Test the function
detect_shape('output_figures\polygon.png')