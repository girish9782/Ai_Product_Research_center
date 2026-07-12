import requests

def get_products():

    url = "https://dummyjson.com/products"

    response = requests.get(url)

    return response.json()["products"]