import httpx

# url = 'https://httpbin.org/get'
url = 'https://jsonplaceholder.typicode.com/posts'
params = {
    "name": "Siyu",
    "language": "Python"
}
r = httpx.get(url=url,params=params)

print("状态码：",r.status_code)
print("URL：",r.url)
print("Type：",r.headers['Content-Type'])
print("JSON：",r.json())

data = r.json()

for i in data[:5]:
    print(i)

print(data[0]["title"])

