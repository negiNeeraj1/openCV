import cv2
import numpy as np
img=cv2.imread("anime.webp")
if img is None:
    print("Image could not load")
else:
    gaussian=cv2.GaussianBlur(img,(5,5),0)
    #mean box blue
    blue=cv2.blur(img,(5,5))
    median_blue=cv2.medianBlur(img,5)
    bilateral=cv2.bilateralFilter(img,9,75,75)
    
    #sharpening_filter:
    sharpening_filter=np.array([[-1,-1,-1],
                                [-1,9,-1],
                                [-1,-1,-1]])
    sharpening_img=cv2.filter2D(img,-1,sharpening_filter)

    #showing some result:
    cv2.imshow("gaussian",gaussian)
    cv2.imshow("blue",blue)
    cv2.imshow("median_blue",median_blue)
    cv2.imshow("bilateral",bilateral)
    cv2.imshow("sharpening_img",sharpening_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
