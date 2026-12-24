# kakao 서비스를 이용하는 택시기사가 손님이 총 50명일떄 조건을 만족하는 총 탑승객 수를 구하는 프로그램을 만들려고 한다.
# 조건
# 1. 손님별 운행 소요시간은 5~50분에서 난수로 정한다.
# 2. 운행소요시간 5~15분인 손님만 매칭한다.
# 3. 실행결과는 매칭되면 [0], 매칭되지 않으면 []로 표시 + 총 탑승객 수도 구할것

from random import *

matched_list = []

for customer in range(1, 51):
    time = int(random() * 50) + 1
    if 5 <= time <= 15:
        cot = f"[0] {customer}번쨰 손님 (소요시간 : {time}분)"
        print(cot)
        matched_list.append(cot)
    elif 15 < time or time < 5:
        print(f"[] {customer}번쨰 손님 (소요시간 : {time}분)")

print(f"\n총 탑승객 : {int(len(matched_list))}")

# 더 효율 --------------------------------------------------------

from random import *

count = 0

for custom in range(1,51):
    ez_time = randint(5,50)
    if 5 <= ez_time <= 15:
        print(f"[0] {custom}번째 손님 (소요시간 : {ez_time}분)")
        count += 1
    else:
        print(f"[] {custom}번쨰 손님 (소요시간 : {ez_time}분)")

print(f"\n총 탑승객 : {count}명 ")