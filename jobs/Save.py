import pandas as pd
import json
# save the data to csv file.

success = "success"
failur = "Failure"
def saveData(comingData, imageName):
    processedData = {
        "image Name": imageName,
        "Image Data": comingData
    }
    try:
        with open("data/data.json", "a") as file:
            json.dump(processedData, file)
        print("Success")
    except Exception as e:
        print("Error:", e) 
