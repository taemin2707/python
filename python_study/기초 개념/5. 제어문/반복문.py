# 반복문은 주로 한꺼번에 여러개의 출력문을 반복 출력할때 주로 쓰인다.
# 파이썬에는 주로 2가지의 반복문이 있는데 for문과 while문이 있다. for문은 기본적으로 while문은 조건을 만족할때 쓰인다.
# 1. for문
# 먼저 for문의 형식은 / for 변수 in 반복 대상:
# (들여쓰기) 실행할 명령1
#          실행할 명령2 / 이다.

# exmaple1

for waiting_no in [1, 2, 3, 4, 5]:
    print("대기번호 : {0}".format(waiting_no)) # {0} 위치에 waiting_no의 값이 들어감.

# 추가 + range()함수 : range()함수는 지정한 범위 안에서 연속한 정수를 반환하는 함수다.
# 형식은 3가지로 / 1.range(숫자) , 2.range(시작 숫자, 끝 숫자), 3.range(시작 숫자, 끝 숫자, 간격)이다.
# 1번 형식은 (입력 숫자 - 1)로 출력하고 2번 형식은 (시작 숫자 ~ 끝 숫자 - 1)까지 출력한다. 3번 형식은 후에 설명하겠다.

# 1번 형식
for waiting_no in range(5):
    print(f"대기번호 : {waiting_no}")

# 2번 형식
for waiting_no in range(1, 6):
    print(f"대기번호 : {waiting_no}")

# 3번 형식
for waiting_no in range(1, 6, 2): # 1부터 6 직전까지 2씩 간격 주기
    print(f"대기번호 : {waiting_no}")

# 다음은 조건을 만족할 동안 반복하는 while문이다.
# while문에서의 조건은 반복할 횟수이고 횟수를 지정하는 것엔 최댓값에서 뺴는 방법과 최대값이 될 때까지 더하는 방법이 있다.
# while문 형식
# while 조건:
#     실행할 명령1
#     실행할 명령2 .....

# example2

# 특정 횟수만 반복

customer = "날두" # 손님 닉네임
index = 5 # 초깃값, 반복 횟수

while index >= 1: # 부르는 횟수가 기입숫자 이상일 때만 실행
    print(f"{customer}님 커피가 준비됐습니다.")
    index -= 1 # 반복 횟수 차감
    print(f"{index}번 남았어요.")
    if index == 0: # 부르는 횟수가 기입숫자가 되었을떄
        print("커피를 폐기처리합니다.")

# 무한 반복

# customer = "메시"
# index = 1

# while True:
#     print(f"{customer}님 커피가 준비됐습니다. 호출 {index}회")
#     index += 1 # 무한 루프에 빠지므로 [ control + c ]키로 터미널 강종하기

# input()함수 인용

customer = "날두"
person = None

while person != customer:
    print(f"{customer}님이 우승하셨습니다! 메달을 받아주시기 바랍니다.")
    person = input("이름이 어떻게 되세요? ")
    if person != customer:
        print("수상자가 아닙니다!")

# 반복문의 흐름 제어하기.
# 반복문의 흐름을 제어하는 키워드엔 continue와 break가 있다.
# continue = 이후 명령들을 실행하지 않고 다음 반복 대상으로 넘어갈 때 사용.
# break = 반복문을 즉시 탈출할떄 사용.

# example3

late_s = [2,5] # 결석한 학생 출석번호

for student in range(1,11): # 출석번호 1~10
    if student in late_s: # 결석한 학생이면
        continue # 다음 학생으로 넘어가기
    print(f"{student}번 학생, 책을 읽어 보세요")

# 추가로 elif 사용

late_s = [1, 3]
no_book = [6]

for student in range(1, 10):
    if student in late_s:
        continue
    elif student in no_book:
        continue
    print(f"{student}번 학생, 책을 읽어 보세요.")

print(f"오늘 수업은 여기까지, {no_book}번 학생은 교무실로 따라와요.")

# for 문 한 줄로 작성하기 - 간결하게 for 문을 한줄로 작성하는 형식
# [ 동작 for 변수 in 반복 대상 ]

student = list(range(1, 6))
print(student)

# 한 줄 for 문으로 각 항목에 100 더하기
student = [i + 100 for i in student]
print(student)

# for 문 작성 시 주의점! - 동작란의 변수명과 변수가 동일해야함.

# 추가 연습

name = ["호날두", "메시", "손흥민"]

name = [len(i) for i in name]
print(name)

# --------------------------

name = ["ronaldo", "messi", "son"]

name = [i.upper() for i in name]
print(name)
