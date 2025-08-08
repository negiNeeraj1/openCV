import cv2
#loading the image
input_image=cv2.imread('imageYuvi.jpg')
#resizing the image
resized_image=cv2.resize(input_image,(800,800))

#cropping the image:
cropped_image=input_image[100:300,100:300]

#rotate image:
rotate_img=cv2.rotate(input_image,cv2.ROTATE_90_CLOCKWISE)

#flipping the image:
flipped_img=cv2.flip(input_image,0)

#converting to grayScale
gray_img=cv2.cvtColor(input_image,cv2.COLOR_BGR2GRAY)

#blur image:
blur_image=cv2.GaussianBlur(input_image,(5,5),0)
 
# #displaying the image:
cv2.imshow("ORIGINAL IMAGE",input_image)
cv2.imshow("RESIZED IMAGE",resized_image)
cv2.imshow("CROPPED IMAGE",cropped_image)
cv2.imshow("ROTATED IMAGE",rotate_img)
cv2.imshow("FLIPPED IMAGE",flipped_img)
cv2.imshow("GRAYSCALE IMAGE",gray_img)
cv2.imshow("BLURRED IMAGE",blur_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
