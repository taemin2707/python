# 1. 입력 장치 만들기
calculation = input("계산식을 입력하세요 : ")
a = int(input("첫 번째 숫자를 입력하세요 : "))
b = int(input("두 번째 숫자를 입력하세요 : "))

if calculation == "+" or calculation == "덧셈":
    print(a + b)
elif calculation == "-" or calculation == "뺄셈":
    print(a - b)
elif calculation == "*" or calculation == "곱셈":
    print(a * b)
elif calculation == "/" or calculation == "나눗셈":
    print(a / b)    