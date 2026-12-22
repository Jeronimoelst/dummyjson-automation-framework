import requests
from utils.logger import logger

BASE_URL = "https://dummyjson.com"

def get_request(endpoint, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"

    logger.info(f"Iniciando petición GET: {url}")

    try:
        response = requests.get(url, timeout=10)

        logger.info(
            f"GET {url} - Status Code: {response.status_code}"
        )

        return response

    except requests.exceptions.RequestException as error:
        logger.error(f"Error en petición GET {url}: {error}")
        raise

def post_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"

    logger.info(f"Iniciando petición POST: {url}")

    try:

        response = requests.post(url, json=payload, timeout=10)
        logger.info(
            f"POST {url} - Status code: {response.status_code}"
            )
        
        return response
    
    except requests.exceptions.RequestException as error:
        logger.error(f"Error en petición POST {url}: {error}")
        raise



def put_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"

    logger.info(f"Iniciando petición PUT: {url}")

    try:
        response = requests.put(url, json=payload, timeout=10)
        logger.info(
            f"PUT {url} - Status code: {response.status_code}"
        )
        return response
    except requests.exceptions.RequestException as error:
        logger.error(f"Error en petición PUT {url}: {error}")
        raise



def patch_request(endpoint, payload, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    logger.info(f"Iniciando peticion PATCH: {url}")

    try:
        response = requests.patch(url, json=payload, timeout=10)

        logger.info(
            f"PATCH {url} - Status code: {response.status_code}"
        )
        return response
    except requests.exceptions.RequestException as error:
        logger.error(f"Error en petición PATCH {url}: {error}")
        raise

def delete_request(endpoint, base_url=BASE_URL):
    url = f"{base_url}{endpoint}"
    logger.info(f"Iniciando peticion DELETE: {url}")

    try:
        response = requests.delete(url, timeout = 10)
        logger.info(
            f"DELETE {url} - Status code: {response.status_code}"
        )
        return response
    except requests.exceptions.RequestException as error:
        logger.error(f"Error en petición DELETE {url}: {error}")
        raise
