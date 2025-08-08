import cv2
input_image=cv2.imread('imageYuvi.jpg')

if input_image is None:
    print("Imgae not found")
else:
    pt1=(50,100)
    pt2=(200,300)
    color=(255,0,0)
    thickness=5
    cv2.line(input_image,pt1,pt2,color,thickness)
    cv2.imshow("LINE DRAWN IMAGE",input_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()