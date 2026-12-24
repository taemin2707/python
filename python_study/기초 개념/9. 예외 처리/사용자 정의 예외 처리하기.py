# 사용자 정의 예외 처리란 사용자의 프로그램 규칙에 맞는 에러를 따로 정의하여 예외 처리하는것 입니다.
# 클래스 형태로 정의하여 작성합니다.

# example1

class BigNumberError(Exception): # 사용자 정의 예외 처리, Exception 클래스 상속
    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return "[오류 코드 001]" + self.msg # 오류 메시지 가공

try:
    print("한 자리 숫자 나누기 전용 계산기입니다.")
    num1 = int(input("첫 번쨰 숫자를 입력해주세요 : "))
    num2 = int(input("두 번쨰 숫자를 입력해주세요 : "))
    if num1 >= 10 or num2 >= 10:
        # 자세한 오류 메시지
        raise BigNumberError(f"입력값 : {num1}, {num2}")
    print(f"{num1} / {num2} = {int(num1 / num2)}")
except ValueError:
    print("값을 잘못 입력했습니다. 한 자리 숫자만 입력하세요.")
except BigNumberError as err: # 사용자 정의 예외 처리
    print("오류가 발생했습니다. 한 자리 숫자만 입력하세요.")
    print(err) # 오류 메시지 출력

# 여기서 __str__() 던더 메서드는 객체를 문자열로 표현할 때 그 문자열(str)을 반환(return)해주는 메서드입니다.
# 필수적으로 return을 함께 사용해야합니다. 형식은 다음과 같습니다.
# class 클래스명:
#     def __str__(self):
#         return f"{self.속성}"