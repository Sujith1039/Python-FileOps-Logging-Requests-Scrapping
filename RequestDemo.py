import requests
payload = {
    'page': '1',
    'content': '2'
}
r = requests.get("https://httpbin.org/basic-auth/Levi/Captain", auth=('Levi','Captain'))

print(r.text)