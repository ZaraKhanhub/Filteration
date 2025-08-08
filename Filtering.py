import cv2
import matplotlib.pyplot as plt
import numpy as np
def display_image(title,image):
    if len(image.shape)==2:
        plt.imshow(image,cmap="gray")
    else:
        plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.show()
def interactive(imagepath):
    image=cv2.imread(imagepath)
    if image is None:
        print("Go to hell!!")
        exit()
    grayimage=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("Weirdest Grayest Ultimately Disgustingly Ridiculous Image", grayimage)
    print("Select a dumb option: 1.Sobel 2.Canny 3.Laplacian 4.Gaussian 5.Median 6.Exit")
    while True:
        choice=input("Enter your choice ")
        if choice=="1":
            sobelx=cv2.Sobel(grayimage,cv2.CV_64F,1,0,ksize=3)
            sobely=cv2.Sobel(grayimage,cv2.CV_64F,0,1,ksize=3)
            combinesobel=cv2.bitwise_or(sobelx.astype(np.uint8),sobely.astype(np.uint8))
            display_image("Sobel",combinesobel)
        else:
            break
interactive("zara.jpg")
