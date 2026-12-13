# 추첨을 통해 치킨 쿠폰 1개, 커피 쿠폰 3개를 주려고 한다. 당첨자를 뽑는 추첨 프로그렘을 개발하세요.

# 조건
# 1. 편의상 추첨자는 20명이고 아이디는 1~20이다.
# 2. 무작위로 추첨하되 중복은 허용하지 않는다.
# 3. random 모듈의 shuffle()과 sample() 함수를 활용한다.
# 4. 치킨은 1명 커피는 3명을 뽑는다.

from random import *
    
# 1. 추첨자 입력 + 세트로 변환
id_coupon = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
id_coupon = list(id_coupon)

# 2. 추첨자 리스트 섞기
shuffle(id_coupon)

# 3. 우선 치킨 추첨자 뽑기
id_coupon2 = sample(id_coupon, 1)

# 4. 치킨 추첨자 리스트에서 빼기
id_coupon = set(id_coupon)
id_coupon2 = set(id_coupon2)

final_list = id_coupon.difference(id_coupon2)

id_coupon2 = list(id_coupon2)
# 다시 리스트 섞고 3명 뽑기
final_list = list(final_list)
shuffle(final_list)

final_list = sample (final_list, 3)

print(""" -- 당첨자 발표 --
 치킨 당첨자 : """ + str(id_coupon2) + """
 커피 당첨자 : """ + str(final_list) + """
 --  축하합니다! -- """)

# 더 깔끔한 방법

# 1. 리스트 생성
User = list(range(1, 21))

# 2. 리스트 섞기
shuffle(User)

# 3. 치킨 당첨자 뽑기 (리스트에서 첫번째 값만 빼고 숫자로 저장)
chicken = sample(User, 1)[0]

# 4. 커피 당첨자 뽑기
User.remove(chicken)
shuffle(User)
coffee = sample(User, 3)

print(f""" -- 당첨자 발표 --
 치킨 당첨자 : {chicken}
 커피 당첨자 : {coffee}
 -- 축하합니다! --""")

# 더 쉽게 가능
ez_list = list(range(1, 21))
shuffle(ez_list)
ez_win = sample(ez_list, 4) # 4명을 한번에 뽑고 치킨 당첨자와 커피 당첨자를 나눈다.
ez_ck = ez_win[0]
ez_coff = ez_win[1:]
print(f""" -- 당첨자 발표 --
 치킨 당첨자 : {ez_ck}
 커피 당첨자 : {ez_coff}
 -- 축하합니다! --""")