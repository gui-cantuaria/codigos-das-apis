import requests
import json

cep = "01310100"
url = f"https://viacep.com.br/ws/{cep}/json/"

response = requests.get(url)
dados = response.json()

print(json.dumps(dados, indent=4, ensure_ascii=False))