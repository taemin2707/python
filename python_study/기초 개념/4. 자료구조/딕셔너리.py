# 딕셔너리 : 딕셔너리는 key와 value로 이루어져 있으며 보통은 key는 단어, value는 뜻을 의미한다. 딕셔너리 또한 사전을 뜻하는 dictionary에서 따옴
# 형식 - 딕셔너리명 = {key1: value1, key2: value2, ...} , key엔 정수형뿐만 아니라 문자열도 넣을수 있다.

# example1

cabinet = {3: "호날두", 100: "메시"} # 빈 딕셔너리는 중괄호만 남기면 된다.
print(cabinet[3])
print(cabinet[100])
print(cabinet.get(3)) # 대괄호 대신 get()함수를 사용해도 좋다.

# 정의되지 않은 key를 전달하였을떄 

print(cabinet.get(5)) # None으로 출력하되 해당하는 값이 없으면 기본값 사용
print("hi")
# print(cabinet[5]) - keyerror 발생

print(cabinet.get(5, "호날두"))

# in연산자를 사용해 특정 key가 딕셔너리에 있는지도 확인가능

# example2

print(3 in cabinet) # 존재할 시엔 ture
print(5 in cabinet) # 없을 시엔 false

# 값 변경 / 추가 / 삭제하기
# 값 변경은 해당 key의 value에 덮어씌우듯 변경하고 추가는 새로운 key와 value를 한쌍으로 추가해야한다.
# 삭제는 del 키워드를 사용해 key에 해당하는 값을 삭제할 수 있다.

# example3

cabinet = {"A-1": "호날두", "A-2": "메시"}
print(cabinet)
cabinet["A-2"] = "네이마르" # 값 변경
cabinet["A-3"] = "손흥민" # 값 추가
print(cabinet)
del cabinet["A-3"] # 값 삭제
print(cabinet)

# 값 확인과 전체 삭제하기

# example4

print(cabinet.keys()) # key 확인
print(cabinet.values()) # value 확인
print(cabinet.items()) # 전체 확인
cabinet.clear() # 해당 딕셔너리 전체 삭제
print(cabinet)