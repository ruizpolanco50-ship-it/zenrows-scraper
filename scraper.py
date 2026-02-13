# pip install zenrows
from zenrows import ZenRowsClient

client = ZenRowsClient("2e65d0aef7f9ac8441d0854f910283c97286cc0b")
url = "https://www.id.me/"
params = {"mode":"auto","response_type":"markdown"}

response = client.get(url, params=params)

print(response.text)
