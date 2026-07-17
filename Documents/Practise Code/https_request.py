import requests
response=requests.get("https://github.com")
response.raise_for_status()
print("status_code:",response.status_code)
data=response.json()
print("a field from json:",data["current_user_url"])
print()
