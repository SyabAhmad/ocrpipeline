from jobs.Read import readImages
from jobs.Process import processImage
from jobs.Save import saveData
from llm.generate import refineThroughLLM
import os
import cv2


if __name__ == "__main__":

    images = os.listdir("images")

    for image in images:

        print(f"\nProcessing: {image}")

        image_path = os.path.join("images", image)

        try:
            print("Starting Image Reading....")

            # Validate image
            test_img = cv2.imread(image_path)

            if test_img is None:
                print("Image is corrupted or path is invalid")
                continue

            # Your custom reader
            imgData, imgPath = readImages(image_path)

            print("Image Read Successfully")
            data, GRAYimage = processImage(imgPath)

            print("Image Processed Successfully")

            print("Calling LLm for refinment...")

            result = refineThroughLLM(data)

            print("Data Refined....")

            # print(data)
            image_name = os.path.basename(imgPath)
            print("Image Name: ", image_name)

            status = saveData(result, image_name)

            print("Image Saved Successfully")



            cv2.imshow(image_name, GRAYimage)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

            

        except Exception as e:
            print(f"Image Read Failed: {e}")
            continue

        print("Image:", image)