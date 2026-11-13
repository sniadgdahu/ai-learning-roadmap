import weather
# import api_client


def info(name):
    data = weather.get_weather(name)
    if data is None:
        return
    # country = api_client.geocoding(name)
    temperature = data['current']['temperature_2m']
    humidity = data['current']['relative_humidity_2m']
    wind = data['current']['wind_speed_10m']


    print(
        "========== 天气查询结果 ==========\n",
        f"城市：{name}\n",
        # f("国家：China"),
        f"温度：{temperature}℃\n",
        f"湿度：{humidity}%\n",
        f"风速：{wind} km/h\n",
        "================================="
    )
