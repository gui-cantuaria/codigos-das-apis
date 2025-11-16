import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.delete(url)

print(f"Status Code: {response.status_code}")