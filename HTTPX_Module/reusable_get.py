import httpx 

def fetch_data(url: str):
    try:
        response = httpx.get(url)
        response.raise_for_status()
        print(response.status_code)
        parsed_json = response.json()
        return response.status_code, parsed_json
    except httpx.RequestError:
        print(f"An error occurred while requesting {url}.")
    except httpx.HTTPStatusError as exc:
        print(f"Error response {exc.response.status_code} while requesting {url}.")
    except Exception as e:
        print(e)

base_url = "https://jsonplaceholder.typicode.com"

fetch_data(f"{base_url}/posts/1")
fetch_data(f"{base_url}/users/1")
fetch_data(f"{base_url}/posts/999999")