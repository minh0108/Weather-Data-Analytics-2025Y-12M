import requests
import numpy as np
import matplotlib.pyplot as plt


# ==================================================
# 1. OpenWeather API 기본 설정
# ==================================================
API_KEY = "94c25ccff0f37ecd07c1002c2ea682aa"   # API Key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


# ==================================================
# 2. 날씨 데이터 요청 함수
#    - 도시 이름을 받아 API 요청
#    - 성공 시 JSON 반환
#    - 실패 시 None 반환
# ==================================================
def get_weather_data(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",   # 섭씨
        "lang": "kr"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=5)

        # HTTP 상태 코드가 200이 아니면 에러 처리
        if response.status_code != 200:
            return None

        return response.json()

    except requests.exceptions.ConnectionError:
        print("❌ 인터넷 연결을 확인하세요.")
    except requests.exceptions.Timeout:
        print("❌ 요청 시간이 초과되었습니다.")
    except requests.exceptions.RequestException:
        print("❌ 알 수 없는 오류가 발생했습니다.")

    return None


# ==================================================
# 3. 날씨 정보 출력 함수
#    - JSON에서 필요한 정보만 추출
# ==================================================
def print_weather_info(weather_data):
    main = weather_data["main"]
    wind = weather_data["wind"]
    city = weather_data["name"]

    print("\n==============================")
    print(f"도시: {city}")
    print("------------------------------")
    print(f"기온       : {main['temp']} °C")
    print(f"체감온도   : {main['feels_like']} °C")
    print(f"습도       : {main['humidity']} %")
    print(f"풍속       : {wind['speed']} m/s")
    print("==============================\n")


# ==================================================
# 6. 온도 데이터 분석 함수 (Numpy 사용)
# ==================================================
def analyze_temperature(temp_list):
    """
    여러 온도 값이 들어있는 리스트를 받아
    평균, 최대, 최소 온도를 계산하는 함수
    """
    temps = np.array(temp_list)

    avg_temp = np.mean(temps)
    max_temp = np.max(temps)
    min_temp = np.min(temps)

    print("온도 분석 결과")
    print(f"평균 온도 : {avg_temp:.2f} °C")
    print(f"최고 온도 : {max_temp:.2f} °C")
    print(f"최저 온도 : {min_temp:.2f} °C")


# ==================================================
# 7. 온도 변화 그래프 출력 함수 (Matplotlib 사용)
# ==================================================
def draw_temperature_graph(temp_list, city_name):
    """
    온도 리스트를 받아 간단한 선 그래프를 그리는 함수
    """
    x = range(len(temp_list))  # 0, 1, 2, ...

    plt.figure()
    plt.plot(x, temp_list, marker='o')
    plt.title(f"{city_name} Temperature Change")
    plt.xlabel("Data Index")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.show()


# ==================================================
# 4. 프로그램 시작 지점
# ==================================================
def main():
    while True:
        city_name = input("도시 이름을 입력하세요 (종료하려면 q): ")

        if city_name.lower() == 'q':
            print("프로그램을 종료합니다.")
            break

        weather_data = get_weather_data(city_name)

        if weather_data is None:
            print("❌ 도시를 찾을 수 없거나 API Key에 문제가 있습니다.")
            continue

        # 현재 온도 추출
        current_temp = weather_data["main"]["temp"]

        # 온도 데이터를 리스트로 저장
        temp_list = [current_temp]

        print_weather_info(weather_data)
        analyze_temperature(temp_list)
        draw_temperature_graph(temp_list, city_name)


# ==================================================
# 5. 실행
# ==================================================
if __name__ == "__main__":
    main()
