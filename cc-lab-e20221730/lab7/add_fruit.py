
import json
import requests

url = 'https://20k3ywx3nh.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

print('POST payload:')
print(json.dumps(new_fruit, indent=4))

final_url = f'{url}/fruit'

response = requests.post(final_url, json=new_fruit)

print('POST status:', response.status_code)
print(json.dumps(response.json(), indent=4))

final_url = f'{url}/fruit/Grapes'

response = requests.get(
    final_url,
    params={'color': 'Green'}
)

print('GET status:', response.status_code)
print(json.dumps(response.json(), indent=4))

