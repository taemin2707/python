# 조건에 알맞게 미세먼지 수치를 입력받아 대기질 상태를 출력하는 함수를 만들어 보세요

# 조건
# 1. get_air_quality라는 이름으로 함수를 만든다.
# 2. 이 함수는 전달값으로 미세먼지 수치를 입력받는다.
# 3. 이 함수는 대기질 상태를 반환한다.
# 4. 미세먼지 수치에 따른 대기질 상태는 다음과 같다.
#    좋음 : 0 ~ 30
#    보통 : 31 ~ 80
#    나쁨 : 81 ~ 150
#    매우 나쁨 : 151 이상
# 5. 함수에 전달되는 전달값은 항상 0 이상의 값이라고 가정한다.

def get_air_quality(micro_dust):
    if micro_dust <= 30:
        return "좋음"
    elif micro_dust <= 80:
        return "보통"
    elif micro_dust <= 150:
        return "나쁨"
    else:
        return "매우 나쁨"

while True:

    try:
        micro_dust = int(input("미세먼지 수치를 입력해주세요 : "))
    except ValueError:
        print("숫자만 입력해주세요.")
        continue

    if micro_dust < 0:
        print("미세먼지 수치 입력은 0이상부터 가능합니다.")
        continue

    state = get_air_quality(micro_dust)
    print(f"대기질 상태는 '{state}'입니다.")
    break
