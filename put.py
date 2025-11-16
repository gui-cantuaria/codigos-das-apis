import requests
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

post_atualizado = {
    'title': 'Título Atualizado',
    'body': 'Este corpo foi atualizado.'
}

response = requests.put(url, json=post_atualizado)
dados = response.json()

print(json.dumps(dados, indent=4))