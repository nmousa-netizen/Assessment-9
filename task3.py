#Use the template below to get started

url = "https://api.nationalize.io/?name=nathaniel"
response = requests.get()

if response.status_code == response :
data = response.json()

else:
    
print(f"Error code: {response}")
name = data[response]
print(name)