# Weather API Tool

一个基于 Python 和 Open-Meteo API 开发的天气查询工具。用户输入城市名称，程序自动获取城市经纬度，并查询该城市的当前天气信息。

## 1. 项目功能

- 输入城市名称进行天气查询
- 通过 Geocoding API 获取城市经纬度
- 通过 Forecast API 获取当前天气数据
- 解析 JSON 响应数据
- 输出城市温度、湿度和风速

## 2. 使用技术

- Python 3
- Requests
- JSON
- REST API
- Open-Meteo API

## 3. 项目结构

```text
api-tool/
├── main.py
├── weather.py
├── api_client.py
├── utils.py
├── requirements.txt
├── README.md
└── .venv/
```

## 4. API 接口

### Geocoding API

根据城市名称查询地理位置，获取纬度和经度。

接口地址：

https://geocoding-api.open-meteo.com/v1/search

### Forecast API

根据城市经纬度查询当前天气数据。

接口地址：

https://api.open-meteo.com/v1/forecast

## 5. 安装与运行

### 创建虚拟环境

```bash
python -m venv .venv
```

### 激活虚拟环境

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

### 安装依赖

```bash
python -m pip install -r requirements.txt
```

### 运行项目

```bash
python main.py
```

根据终端提示输入城市名称，即可查询天气。

## 6. 输出示例

```text
城市名称：北京

========== 天气查询结果 ==========
城市：北京
温度：18.5℃
湿度：65%
风速：12.3 km/h
=================================
```

## 7. 数据来源

天气数据由 Open-Meteo API 提供：

https://open-meteo.com/