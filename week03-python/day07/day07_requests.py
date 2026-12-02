"""
Requests是用于向服务器发送HTTP请求，
requests 是 Python 中一个非常常用的 HTTP 请求库。
它的作用是：让 Python 程序能够与服务器进行通信。
几个重要属性和方法：
属性 / 方法	            作用
r.status_code	    获取 HTTP 状态码
r.text	            获取响应文本
r.json()	        将 JSON 响应解析为 Python 对象
r.headers	        获取响应头
r.url	            获取实际请求 URL(就是发出请求的url的具体内容，因为可能有些参数没有写出来之类的)
r.request.method	获取实际发送的请求方法
"""

import requests

"""
1.找到服务器地址：https://api.github.com/events
2.使用 GET 方法向服务器发送请求。根据API接口文档来选取对应功能的方法
3.将服务器返回的响应保存到变量 r 中。r其实是response对象
GET：我要数据。
POST：我要提交数据。
PUT：我要更新资源。
DELETE：我要删除资源。
HEAD：我只想看看响应头。
OPTIONS：我想知道你支持哪些请求方法。
put和post需要说明具体的内容，也可能不是data格式，也可以是json格式或者其它格式
"""
r = requests.get('https://api.github.com/events')
# r = requests.post('https://httpbin.org/post',data={'key':'value'})
# r = requests.put('https://httpbin.org/put', data={'key': 'value'})
# r = requests.delete('https://httpbin.org/delete')
# r = requests.head('https://httpbin.org/get')
# r = requests.options('https://httpbin.org/get')


"""
如果想要在url中添加参数，手写url的话，就可以在url后面加上？，然后将参数以
键值对的形式写在后面，但是在requests库中，可以直接将参数写成字典的形式，
然后再把这个字典传递给提交方法中的params参数
请注意，任何值为 None 的字典键都不会被添加到 URL 的查询字符串中。
"""

# payload = {'key1': 'value1', 'key2': 'value2'}
# r = requests.get('https://httpbin.org/get', params=payload)
print(r.headers['Content-Type'])
#可以通过r.encoding知道requests响应的编码方式，
# 也可以对其进行设置，这样之后每次都会调用我们设置好的编码方式
print(r.encoding)

#另外可以自定义头部信息
# url = 'https://api.github.com/some/endpoint'
# headers = {'user-agent': 'my-app/0.0.1'}
# r = requests.get(url, headers=headers)


"""
.json() 不是将数据转换为 JSON 格式，
而是将 JSON 格式的响应正文解析为 Python 对象。
"""