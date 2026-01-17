import requests
API_URL="https://jsonplaceholder.typicode.com/users"

def fetch_users():
    try:
        response = requests.get(API_URL, timeout = 5)
        if response.status_code == 200:
            return response.json()
        else:
            print("Api Failed with Status Code: ",response.status_code)
            return []
    except requests.exception.RequestException as e:
        print("Api request Error:",e)
        return []
        
