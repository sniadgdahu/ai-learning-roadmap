"""
写api接口调用
"""
import requests


"""
geocoding-api必须要接收有城市名称的参数
"name":"BeiJing",城市名称
    "count":1,  返回数据数目
    "language" : "zh",  返回的语言种类，中文就是zh
    "format":"json"   返回的文本格式
"""

def geocoding(name):
    url = 'https://geocoding-api.open-meteo.com/v1/search'
    params = {
        "name":name,
        "count":1,
        "language" : "zh",
        "format":"json"
    }
    
    r = requests.get(url=url,params=params,timeout=10)
    r.raise_for_status()

    return r.json()

"""
"latitude": latitude,  纬度设置
"longitude": longitude,  经度设置
"current": "temperature_2m,relative_humidity_2m,wind_speed_10m",需要查询的当前天气指标
"timezone": "auto" 时区设置
"""
def forecast(longitude,latitude):
    url = 'https://api.open-meteo.com/v1/forecast'
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto"
    }
    
    #timeout超时会报超时的错误，是异常检查
    r = requests.get(url = url,params=params,timeout=10)
    #状态码出错会报状态码的错，是异常检查
    r.raise_for_status()
    
    
    return r.json()


    

