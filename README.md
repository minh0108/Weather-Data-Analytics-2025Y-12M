# Weather-Data-Analytics-2025Y-12M
대학교 1학년 2학기 파이썬 수업 과제 미니 프로젝트 제작 ( Weather Data Analytics Mini Project (Python) )

# Weather Data Analytics Mini Project

## 1. 프로젝트 개요
이 프로젝트는 OpenWeather API를 사용하여 사용자가 입력한 도시의
현재 날씨 정보를 조회하고, 온도 데이터를 분석 및 시각화하는
파이썬 기반 미니 프로젝트입니다.

---

## 2. 주요 기능
- 도시 이름 입력을 통한 현재 날씨 조회
- 기온, 체감온도, 습도, 풍속 출력
- numpy를 이용한 온도 데이터 분석 (평균, 최고, 최저)
- matplotlib을 이용한 온도 그래프 시각화
- 여러 도시를 연속으로 조회 가능 (q 입력 시 종료)

---

## 3. 실행 환경
- Python 3.x

### 사용 라이브러리
- requests
- numpy
- matplotlib

---

## 4. 실행 방법
1. 필요한 라이브러리 설치
pip install -r requirements.txt

2. 프로그램 실행
python main.py

3. 도시 이름을 입력하여 날씨 정보 확인  
   종료하려면 `q` 입력

---

## 5. 참고 사항
- OpenWeather API를 사용하였으며, API Key는 개인 키를 사용합니다.
- 본 프로젝트는 파이썬 수업 미니 프로젝트 과제로 제작되었습니다.
