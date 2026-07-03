import requests

BASE_URL = "http://127.0.0.1:8000"

JOB_ID = 3  # Change this to the desired job ID

for candidate_id in range(3, 76):  # 3 to 75 inclusive

    response = requests.post(
        f"{BASE_URL}/jobs/{JOB_ID}/apply",
        json={
            "candidate_id": candidate_id
        }
    )

    if response.ok:
        print(f"✅ Candidate {candidate_id} applied successfully.")
    else:
        print(
            f"❌ Candidate {candidate_id} failed "
            f"({response.status_code}): {response.text}"
        )