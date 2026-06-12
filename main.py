import cv2
image = cv2.imread("5.1.png")
cv2.namedWindow("image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("image", 500,500)
cv2.imshow("image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("the dimensions of the image is: ", image.shape)