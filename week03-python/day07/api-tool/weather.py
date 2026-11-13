"""
写天气查询逻辑
"""

import api_client
import logging



def get_weather(name):
    geo_data = api_client.geocoding(name)
    """
    dic.get()
    student = {
    "name": "Tom",
    "age": 20
}
    student.get("score")字典元素访问没有的键就会得到None，而不会报错
    """
    #如果没有 results 这个键，就返回空列表
    result = geo_data.get("results",[])
    if not result:
        logging.warning(f"没有找到城市：{name}")
        print("没有找到这个城市，请检查城市名称。")
        return None
    longitude = result[0]["longitude"]
    latitude = result[0]["latitude"]
    return api_client.forecast(longitude,latitude)


