from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import requests

BASE_URL = "http://127.0.0.1:8000"

payload = {
    "sender_id": 101,
    "receiver_id": 102,
    "amount": 3000000
}

barrier = Barrier(2)


def send_transfer():
    barrier.wait(timeout=10)

    return requests.post(
        f"{BASE_URL}/transfers",
        json=payload,
        timeout=10
    )


with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [
        executor.submit(send_transfer)
        for _ in range(2)
    ]

    responses = [future.result() for future in futures]

for response in responses:
    print(response.status_code, response.json())

assert sorted(r.status_code for r in responses) == [201, 400]

for response in responses:
    if response.status_code == 400:
        assert response.json()["detail"] == "Insufficient funds"

print("TC-026: PASSED")