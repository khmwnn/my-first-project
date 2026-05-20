import requests
import re  # 用来判断是否包含中文

# 高德地图API KEY
KEY = "769e0205a897baeeb8c0c0289a8f8be8"


def get_weather(city, option):
    url = "https://restapi.amap.com/v3/weather/weatherInfo"

    # ================== 核心判断：必须包含中文 ==================
    city = city.strip()

    # 1. 空值
    if not city:
        print("❌ 请输入正确城市")
        return

    # 2. 不包含中文 → 错误
    if not re.search(r'[\u4e00-\u9fa5]', city):
        print("❌ 请输入正确城市（必须是中文城市名）")
        return

    # ------------------------------------------------
    # 选项1：实况天气
    # ------------------------------------------------
    if option == '1':
        params_base = {
            "city": city,
            "key": KEY,
            "extensions": "base",
            "output": "json"
        }
        try:
            res_base = requests.get(url, params=params_base, timeout=10)
            data_base = res_base.json()

            if data_base["status"] == "1":
                if data_base["lives"]:
                    weather = data_base["lives"][0]
                    print("\n======= 当前天气 =======")
                    print(f"城市：{weather['city']}")
                    print(f"天气：{weather['weather']}")
                    print(f"温度：{weather['temperature']}℃")
                    print(f"风向：{weather['winddirection']}风")
                    print(f"湿度：{weather['humidity']}%")
                    print(f"更新时间：{weather['reporttime']}")
                    print("========================\n")
                else:
                    print("❌ 无法查询到当前城市")
            else:
                print("❌ 请输入正确城市")

        except Exception as e:
            print("🌐 网络异常，请检查连接")

    # ------------------------------------------------
    # 选项2：预报天气
    # ------------------------------------------------
    elif option == '2':
        params_all = {
            "city": city,
            "key": KEY,
            "extensions": "all",
            "output": "json"
        }
        try:
            res_all = requests.get(url, params=params_all, timeout=10)
            data_all = res_all.json()

            if data_all["status"] == "1":
                if data_all["forecasts"]:
                    print("\n======= 该城市未来4天天气预报 =======")
                    forecasts = data_all["forecasts"][0]["casts"]
                    for day in forecasts:
                        print(f"【{day['date']}】")
                        print(f"白天：{day['dayweather']}，最高 {day['daytemp']}℃")
                        print(f"夜间：{day['nightweather']}，最低 {day['nighttemp']}℃")
                        print(f"风向：{day['daywind']}，风力 {day['daypower']} 级")
                        print("-" * 30)
                else:
                    print("❌ 无法查询到当前城市")
            else:
                print("❌ 请输入正确城市")

        except Exception as e:
            print("🌐 网络异常，请检查连接")

    else:
        print("⚠️ 请输入 1 或 2 来选择查询模式")


if __name__ == "__main__":
    city = input("请输入城市名称（如：南昌市）：")
    option = input("输入1查询实时天气，输入2查询未来4天预测天气：")
    get_weather(city, option)