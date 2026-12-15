# 1. 입력 장치 만들기
calculation = input("계산식을 입력하세요 : ")
a = float(input("첫 번째 숫자를 입력하세요 : "))
b = float(input("두 번째 숫자를 입력하세요 : "))

if calculation in ["+", "덧셈", "더하기"]:
    print(a + b)
elif calculation in ["-", "뺄샘", "뺴기"]:
    print(a - b)
elif calculation in ["*", "x", "곱셈", "곱하기"]:
    print(a * b)
elif calculation in ["/", "나눗셈", "나누기"]:
    print(a / b) 
else:
    print("계산식을 다시 입력해주세요.")
    