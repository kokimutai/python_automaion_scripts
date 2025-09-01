import requests

# Where USD is the base currency you want to use
url = 'https://v6.exchangerate-api.com/v6/8f63e0d18175466a346d1d33/latest/USD'

# Making our request
response = requests.get(url)
data = response.json()

# Your JSON object
print(data)