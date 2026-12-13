# 월에 4번 모이는데, 3번은 온라인, 1번은 오프라인으로, 
# 조건에 맞는 오프라인 모임 날짜를 랜덤으로 뽑는 프로그램을 만들어보겠습니다.

# 조건 1 : 날짜를 무작위로 뽑아야 합니다.
# 조건 2 : 월별 일수가 다르므로 최소 일수인 28일을 기준으로 랜덤으로 뽑아야 합니다.
# 조건 3 : 매월 1일~3일은 모임을 준비해야함으로 제외하고 랜덤으로 뽑아야 합니다.

from random import random # random 모듈을 불러옵니다. 

offline_meeting_date = int(random() * 25) + 4 # 4~28일 사이의 랜덤한 날짜를 뽑습니다.
print("이번달 오프라인 모임 날짜는 " + str(offline_meeting_date) + "일로 선정되었습니다.")

# 더 쉽게

from random import randint

offline_meeting_date = randint(4, 28)
print("이번달 오프라인 모임 날짜는 " + str(offline_meeting_date) + "일로 선정되었습니다.")