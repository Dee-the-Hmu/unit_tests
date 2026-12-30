import requests

def get_temperature(url):
    response = requests.get(url)
    data = response.json()

    return data["temperature"]

def get_windspeed(url):
    response = requests.get(url)
    data = response.json()

    return data["windspeed"]


