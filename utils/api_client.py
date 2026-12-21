import requests

BASE_URL = "https://dummyjson.com"

def get_request(endpoint, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    response = requests.get(url, timeout=10)

    return response

def post_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    response = requests.post(url, json=payload, timeout=10)

    return response

def put_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    response = requests.put(url, json=payload, timeout=10)

    return response

def patch_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    response = requests.patch(url, json=payload, timeout=10)

    return response

def delete_request(endpoint, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    response = requests.delete(url, timeout=10)

    return response