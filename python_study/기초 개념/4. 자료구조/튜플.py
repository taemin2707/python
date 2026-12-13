# 튜플 = 리스트의 읽기 전용 버전이지만 리스트와 달리 처음 정의할떄를 제외하고 값의 변경이나 추가, 삭제가 불가능함.
# 값의 순서도 바꿀 수 없다. 그 대신 리스트보다 속도가 빠름

# example1

menu = ("피자", "치킨")
print(menu[0])
print(menu[1])

(name, age, hobby) = ("호날두", 41, "발롱도르 수상")
print(name, age, hobby)

# 튜플로 변수를 손쉽게 바꿀 수 있다

(departure, arrival) = ("맨유", "알 나스르")
print(departure, ">", arrival)
(departure, arrival) = (arrival, departure)
print(departure, ">", arrival)
