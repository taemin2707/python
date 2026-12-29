# 연산자를 이용해 다음 조건을 충족하는 온도 단위를 변환하는 프로그램을 만들어 보세요.

# 조건
# 1. 섭씨 온도를 저장하기 위한 변수를 만든다.
# 2. 다음 공식을 이용해 섭씨 온도를 화씨 온도로 변환하고 새로운 변수에 저장한다.
# 화씨 온도 = (섭씨 온도*9/5)+32
# 3. 섭씨 온도와 화씨 온도를 다음과 같이 출력한다.

# 실행결과
# 1. 섭씨 온도가 30도일 떄
# 섭씨 온도 : 30
# 화씨 온도 : 86.0

# 2. 섭씨 온도가 10도일 떄
# 섭씨 온도 : 10
# 화씨 온도 : 50.0

while True:
    try:
        tempC = float(input("섭씨 온도를 입력해 주세요 : "))
    except ValueError:
        print("숫자만 입력해주세요.")
        continue

    tempF = (tempC*9/5)+32

    if tempC == int(tempC):
        C_out = int(tempC)
    else:
        C_out = tempC

    if tempF == int(tempF):
        F_out = int(tempF)
    else:
        F_out = round(tempF, 2)

    print(f"섭씨 온도 : {C_out}\n화씨 온도 : {F_out}")
    break
