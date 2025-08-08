import cv2
img= cv2.imread('imageYuvi.jpg')

if img is not None:
    # The putText function requires the color in BGR format as a tuple, not a single tuple
    #resize the image
    resized_img=cv2.resize(img,(500,700))
    cv2.putText(resized_img, 'OpenCV', (50,50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
    cv2.imshow("TEXT DRAWN IMAGE", resized_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")