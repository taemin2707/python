# 리스트 생성하기.

# 지하철 칸별로 10명, 20명, 30명 승차라고 한다면
# subway1 = 10
# subway2 = 20
# subway3 = 30
# 위와 같이 변수마다 값을 하나씩 넣었지만 리스트는 여러 값을 넣을 수 있다. 

subway = [10, 20, 30]
print(subway)

# 값 추가 / 삽입 / 삭제하기 : 문자열도 동일하게 표현가능하고 각각의 기능들을 지정할수있다

# example2

GOAT = ["호날두", "메시", "네이마르"]
print(GOAT)

# 메시의 축구선수 고트 순위는?

print(GOAT.index("메시")) # 인덱스는 0부터 시작함으로 1이 나옴

# 추가는 append(추가할 값)로 이 함수는 리스트 끝에 값을 추가 + insert() 함수로 중간에 값을 삽입할 수 있다. 삽입할 위치는 인덱스로 지정해야함
# 삭제는 pop() 함수로 하나씩 꺼내어 삭제 가능 + 리스트에서 값이 더 이상 필요하지 않을 떄 또는 새 값을 저장하고 싶을 떄 clear() 함수 사용

# example3

# 1-1 append()

GOAT.append("손흥민")
print(GOAT)

# 1-2 insert() - 야말을 호날두와 메시 사이(인덱스 1 위치)에 삽입

GOAT.insert(1,"야말")
print(GOAT)

# 2-1 pop()

print(GOAT.pop()) # 지정하지 않을 시 리스트 끝에서부터 삭제함
print(GOAT)
print(GOAT.pop(2)) # 인덱스로 지명 후 원하는 리스트 삭제 가능
print(GOAT)

# 2-2 clear()

GOAT.clear()
print(GOAT)

# count() 함수로 리스트안에 같은 값이 몇개인지 확인이 가능하다.

# example4

GOAT = ["호날두", "메시", "네이마르"]
GOAT.append("호날두")
print(GOAT)
print(GOAT.count("호날두"))

# 숫자로 구성된 리스트를 sort()함수로 정렬시킬 수 있다.

# example5

num_list = [4, 1, 2, 0, 5, 3]
num_list.sort() # 오름차순 정렬
print(num_list)
num_list.sort(reverse=True) # 내림차순 정렬
print(num_list)
num_list.reverse() # 순서 뒤집기
print(num_list)

# 리스트 확장하기 - 리스트는 반드시 자료형의 값만 넣을 필요는 없음. 정수형, 실수형, 문자열, 볼형, 심지어 리스트도 넣을수 있음
# 리스트를 extend()함수로 합칠 수도 있음

# example6

mix_list = ["호날두", 7, True, [5, 4, 3, 2, 1]]
print(mix_list)

#리스트 합치기

num_list = [100, 200]
num_list.extend(mix_list)
print(mix_list)
print(num_list)