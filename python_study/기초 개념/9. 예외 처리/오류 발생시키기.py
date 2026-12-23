# 오류 발생은 보통 직접 작성한 프로그램에서 허용되지 않은 
# 동작을 하려고 할 때 의도적으로 오류를 발생시키기위해 작성합니다.
# 형식은 다음과 같습니다.
# raise 오류 종류

# example1 

try:
    print("한 자리 숫자 나누기 전용 계산기입니다.")
    num1 = int(input("첫 번쩨 숫자를 입력해주세요 : "))
    num2 = int(input("두 번쩨 숫자를 입력해주세요 : "))
    if num1 >= 10 or num2 >= 10:
        raise ValueError
    print(f"{num1} / {num2} = {int(num1 / num2)}")

except ValueError:
    print("값을 잘못 입력했습니다. 한 자리 숫자만 입력하세요.")

# 입력칸에 두 자리 수를 입력하면 오류로 예외 처리되는 것을 확인할 수 있습니다.