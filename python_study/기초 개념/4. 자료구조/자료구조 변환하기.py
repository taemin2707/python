# 리스트를 튜플로, 튜플을 세트로, 세트를 리스트로 변환이 가능하다.
# type()함수로 자료구조를 파악하고 변환이 가능하다.

# example1

menu = {'커피', '주스', '우유'}
print(menu)
print(type(menu)) # 자료구조 확인

# 리스트로 변환하기

menu = list(menu)
print(menu, type(menu))

# 튜플로 변환

menu = tuple(menu)
print(menu, type(menu))

# 세트로 변환

menu = set(menu)
print(menu, type(menu))