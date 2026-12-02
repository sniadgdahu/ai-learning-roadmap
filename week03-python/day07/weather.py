import json

weather_json = """
{
    "location": {
        "city": "Tokyo",
        "country": "Japan"
    },
    "current": {
        "temperature_2m": 18.5,
        "relative_humidity_2m": 65,
        "wind_speed_10m": 12.3
    }
}
"""

data = json.loads(weather_json)

print(
    f'城市名称:{data["location"]["city"]}\n',
    f'当前温度:{data["current"]["temperature_2m"]}\n',
    f'当前湿度:{data["current"]["relative_humidity_2m"]}\n',
    f'当前风速:{data["current"]["wind_speed_10m"]}\n',
    f'当前温度和风速的总和:{(data["current"]["temperature_2m"]+data["current"]["wind_speed_10m"])}'
    )