import os
import requests

URL = "http://127.0.0.1:8000/candidates/upload"

folder = "resumes"

for file in os.listdir(folder):

    if file.endswith(".pdf"):

        with open(os.path.join(folder, file), "rb") as pdf:

            files = {
                "file": pdf
            }


            response = requests.post(
                URL,
                files=files,
            )

            print(file, response.status_code)