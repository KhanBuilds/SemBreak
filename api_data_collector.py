import requests 
import json
url="https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)

if response.status_code ==200:
    data=response.json()
    print(f"Task Title: {data['title']}")
    print(f"Completed: {data['completed']}")

    with open('file3.json', 'w') as j:
        json.dump(data, j, indent=4, sort_keys=True,)
        print("Data saved to file")