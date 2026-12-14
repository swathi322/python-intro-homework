
import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)
data = response.json()
#print(data)
# Output: {'name': 'michael', 'age': 40, 'count': 112758}

name = data.get("name")
age = data.get("age")
birthday = data.get("birthday","Not available")

print("Name:", name)
print("Predicted age:", age)
print("Birthday:", birthday)


