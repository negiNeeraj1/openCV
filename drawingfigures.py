import cv2
import numpy as np
import os

# Create output directory if it doesn't exist
output_dir = 'output_figures'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Create a blank canvas (black background)
img = np.zeros((512,512,3), np.uint8)

# Draw a blue rectangle
rectangle_img = img.copy()
cv2.rectangle(rectangle_img, (100, 100), (400, 400), (255, 0, 0), 3)  # Blue rectangle
cv2.imwrite(os.path.join(output_dir, 'rectangle.png'), rectangle_img)

# Create and draw a circle
circle_img = img.copy()
cv2.circle(circle_img, (256, 256), 100, (0, 255, 0), 3)  # Green circle
cv2.imwrite(os.path.join(output_dir, 'circle.png'), circle_img)

# Create and draw a line
line_img = img.copy()
cv2.line(line_img, (100, 100), (400, 400), (0, 0, 255), 3)  # Red line
cv2.imwrite(os.path.join(output_dir, 'line.png'), line_img)

# Create and draw text
text_img = img.copy()
cv2.putText(text_img, 'OpenCV', (150, 256), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)
cv2.imwrite(os.path.join(output_dir, 'text.png'), text_img)

#create and draw a polygon
polygon_img = img.copy()    
points = np.array([[256, 150], [356, 256], [306, 356], [206, 356], [156, 256]], np.int32)
points = points.reshape((-1, 1, 2))
cv2.polylines(polygon_img, [points], isClosed=True, color=(255, 255, 0), thickness=3)  # Yellow pentagon
cv2.imwrite(os.path.join(output_dir, 'polygon.png'), polygon_img)

# Display all images
images = [rectangle_img, circle_img, line_img, text_img, polygon_img]
titles = ['Rectangle', 'Circle', 'Line', 'Text', 'Polygon']

for img, title in zip(images, titles):
    cv2.imshow(title, img)

cv2.waitKey(0)
cv2.destroyAllWindows()
