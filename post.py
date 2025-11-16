import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

novo_post = {
    'title': 'Meu Post Novo',
    'body': 'Esse é o conteúdo do post.'
}

response = requests.post(url, json=novo_post)
dados = response.json()

print(json.dumps(dados, indent=4))