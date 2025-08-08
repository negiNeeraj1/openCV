import cv2
input_image=cv2.imread('imageYuvi.jpg')
if input_image is not None:
    gray_image=cv2.cvtColor(input_image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("GRAY IMAGE",gray_image)
    cv2.imwrite("new_gray_image.jpg",gray_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not loaded successfully")
