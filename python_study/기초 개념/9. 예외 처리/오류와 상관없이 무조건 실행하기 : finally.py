# finally : finally는 try 문에서 오류가 발생하든 말든 try 문을 벗어나는 시점에서 무조건 실행되는 구문입니다.
# finally는 try와 except로 이루어진 구문의 가장 밑에 정의합니다. 형식은 다음과 같습니다.
# finally:
#     실행할 명령1
#     실행할 명령2

class BigNumberError(Exception):
    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return self.msg

try:
    print("한 자리 숫자 나누기 전용 계산기입니다.")
    num1 = int(input("첫 번째 숫자를 입력하세요 : "))
    num2 = int(input("두 번째 숫자를 입력하세요 : "))
    if num1 >= 10 or num2 >= 10:
        raise BigNumberError(f"입력값 {num1}, {num2}")
    print(f"{num1} / {num2} = {int(num1 / num2)}")
except ValueError:
    print("값을 잘못 입력하였습니다. 한 자리 숫자만 입력하세요.")
except BigNumberError as err:
    print("오류가 발생하였습니다. 한 자리 숫자만 입력하세요.")
    print(err)
finally: # 오류 발생 여부와 상관없이 항상 실행
    print("계산기를 이용해 주셔서 감사합니다.")