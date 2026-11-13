"""
与用户进行交互
"""
import utils
import logging
import requests

def main():
    logging.info("天气查询程序启动")
    while True:
        city = input("城市名称： ").strip()
        if city == "":
            logging.warning("用户输入了空城市名称")
            print("城市不能为空，请重新输入！")
        else:
            break
   
    try:
        utils.info(city)
    except requests.exceptions.RequestException as e:
        logging.error("天气 API 请求失败：%s", e)
        print("网络请求失败，请检查网络连接或稍后重试！")



logging.basicConfig(
level=logging.INFO,
format="%(asctime)s %(levelname)s %(message)s"
)




if __name__ == "__main__":
    main()