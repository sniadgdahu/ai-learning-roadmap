"""
调用API，去浏览器上获取一首歌
"""

import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term=" + sys.argv[1])

#用json.dumps()函数来美化打印json信息的格式
# print(json.dumps(response.json(),indent= 2))

#直接从json中获取我们需要的歌曲名字
o = response.json()

for result in o["results"]:
    print(result["trackName"])
