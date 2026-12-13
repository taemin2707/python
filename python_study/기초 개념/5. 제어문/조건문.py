# 조건에 따라 동작이 달라질떄 분기한다고 한다. 
# 코드에서 분기할 때는 조건문으로 보통 작성하는데 기본으로 if문을 사용한다.
# if 다음에 분기할 조건을 넣고 끝에 콜론(:)을 붙인다. 다음 줄에 실행할 명령문을 작성하되
# if문에 속한 명령문인지 알수있게 들여쓰기(4칸)를 해서 구분한다. 
# 조건문엔 if 와 elif, 그리고 else로 되어있고 if를 제외한 나머지는 각각 상황에 맞게 쓰인다
# 형식은 if 조건:
#     실행할 명령

# example1

weather = "비"
if weather == "비": # 대입 연산자가 아닌 비교 연산자(==) 사용
    print("우산을 챙기세요.")

# 복수 조건 = elif 문

weather = "미세먼지"
if weather == "비":
    print("우산을 챙기세요.") # 1번
elif weather == "미세먼지":
    print("마스크를 챙기세요.") # 2번

# 모든 조건이 맞지 않을 때 = else 문

weather = "맑음"
if weather == "비":
    print("우산을 챙기세요.")
elif weather == "미세먼지":
    print("마스크를 챙기세요.")
else:
    print("준비물이 필요 없어요.")

# input()으로 값 입력받아 비교하기.
# input()함수를 사용하면 사용자에게 값을 받을수있다.
# 이때 항상 문자열 형태로 변수에 저장해 숫자를 입력해도 문자열로 인식함으로 주의해야함.

weather = input("오늘의 날씨를 알려주세요. : ")
print(weather)

weather = input("오늘의 날씨를 알려주세요. : ")

if weather == "비" or weather == "눈": # 조건 변경
    print("우산을 챙기세요.")
elif weather == "미세먼지":
    print("마스크를 챙기세요.")
else:
    print("준비물이 필요 없습니다.")

# 문자열을 정수값으로 변환해야할떄

temp = int(input("오늘의 기온을 입력해주세요. : "))

if 30 <= temp: # 30도 이상 
    print("너무 더우니 외출을 자제해주시기 바랍니다.")
elif 10 <= temp < 30: # 30도 이하 / temp and temp로 나눠 쓸수있음
    print("활동하기 좋은 기온입니다.")
elif 0 <= temp < 10: # 0도 이상 10도 이하
    print("외투를 챙기시기 바랍니다.")
else: # 0도 미만인 모든 경우
    print("기온이 낮으니 외출을 자제하시기 바랍니다.")

# 더 쉬운 방법

temp = int(input("오늘의 기온을 입력해주세요. : "))

if temp >= 30:
    print("너무 더우니 외출을 자제해주시기 바랍니다.")
elif temp >= 10:
    print("활동하기 좋은 기온입니다.")
elif temp >= 10:
    print("외투를 챙기시기 바랍니다.")
else:
    print("기온이 낮으니 외출을 자제하시기 바랍니다.")