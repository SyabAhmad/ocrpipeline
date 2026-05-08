import cv2


def readImages(imagePath):

    imageData = cv2.imread(imagePath)

    if imageData is None:
        raise ValueError(f"No image found at path: {imagePath}")

    # Display image
    # cv2.imshow("Image Preview", imageData)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

    # print(imageData)

    return imageData, imagePath