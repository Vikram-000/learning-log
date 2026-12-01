import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/posts/1")
print(f"Status Code: {response.status_code}")
print(f"Status: {response.is_success}")
print(f"Header: {response.headers}")
json_data = response.json()
print(f"Json title: {json_data["title"]} \nJson body: {json_data["body"]}")
