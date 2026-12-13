# 세트(set) = 집합이라고도 표현함. 세트는 중복을 허용하지 않고, 데이터 순서도 보장하지 않는다.
# 수학에서의 집합을 표현할 때와 동일하게 값을 쉼표(,)로 구분하고 중괄호로 정의한다.

# example1

Test_set = {1, 2, 3, 3, 3}
print(Test_set)

# 교집합 = &기호 또는 intersection()함수, 합집합 = |기호 또는 union()함수
# 차집합 = -기호 또는 difference()함수 , 추가(add) , 삭제(remove)
# 중괄호 대신 set()로도 정의가 가능함

# example2

GOAT = {"호날두", "아르테타", "메시"}
JOAT = set(["메시", "비닐신", "손흥민"]) # 빈세트는 그냥 빈괄호만

# 교집합
print(GOAT & JOAT)
print(GOAT.intersection(JOAT))

# 합집합
print(GOAT | JOAT)
print(GOAT.union(JOAT)) 

# 차집합
print(GOAT - JOAT)
print(GOAT.difference(JOAT))

# 추가
JOAT.add("음바페")
print(JOAT)

# 삭제
GOAT.remove("메시")
print(GOAT)