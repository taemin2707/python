# 지역 변수와 전역 변수
# 지역 변수 = 함수 내에서만 사용 가능(함수 호출시 만들고 함수가 끝나면 삭제), 전역 변수 = 프로그램내에서 어디서든 사용 가능

# example1

gun = 10

def checkpoint(soldiers): # 경계근무
    global gun # 전역 공간에 있는 gun 사용
    gun = gun - soldiers
    print(f"[함수 내] 남은 총 : {gun}")

print(f"전체 총 : {gun}")
checkpoint(2) # 2명이 경계 근무 나감
print(f"남은 총 : {gun}")

# 일반적으로 전역 변수를 많이 사용하게 된다면 코드관리가 어려워지니 밑에 있는 코드를 참고할것

def checkpoint_ret(gun, soldiers):
    gun = gun - soldiers
    print(f"[함수 내] 남은 총 : {gun}")
    return gun # return으로 바뀐 gun의 값을 밖으로 뺴낼 수 있다

gun = checkpoint_ret(gun,2)
print(f"남은 총 : {gun}")