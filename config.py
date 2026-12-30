import os 

def get_mode():
    return os.getenv("APP_MODE", "development")
    # syntax os.getenv("NAME", default if doesn't exist)

def get_api_url(): 
    return os.getenv("API_URL", "https://default-api.com")
