
import json
import requests

url = 'https://20k3ywx3nh.execute-api.us-east-1.amazonaws.com/v1'

fruit = 'Apple'
color = 'Red'

final_url = f'{url}/fruit/{fruit}'

response = requests.get(
    final_url,
    params={'color': color}
)

print('Status code:', response.status_code)
print(json.dumps(response.json(), indent=4))

