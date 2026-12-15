# 입력은 프로그램에 값을 넣는 것을 의미합니다.
# input() 함수로 사용자의 키보드로 값을 입력받습니다. 앞의 교육 과정에서 많이 사용했으니 바로 예제를 살펴보겠습니다.

# example1

answer = input("아무 값이나 입력하세요 : ")
print(f"입력한 값은 {answer}입니다.")

# 입력받은 값은 항상 문자열(str)로 인식하며 
# 추가적으로 다른목적으로 사용할땐 서로 조건을 맞춰서 자료형을 변경해줘야한다.
# ex) 숫자 연산 목적으로 사용할땐 문자열을 int 자료형으로 변경해줘야한다.

# example2

number = input("숫자를 입력하세요 : ")
print(type(number))
print(type(int(answer)))
print(type(float(answer)))
