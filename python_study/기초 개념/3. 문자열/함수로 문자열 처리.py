# 파이썬 주 문자열 함수 정리
# lower() : 문자열을 소문자로 변환 , upper() : 문자열을 대문자로 변환
# islower() : 문자열이 소문자인지 확인 , isupper() : 문자열이 대문자인지 확인
# replace() : 문자열 바꾸기 , count() : 문자열이 총 나온 횟수 + len() : 문자열의 길이 정보(공백까지 모두 포함)
# index() : 찾는 문자열의 인덱스(없을시 오류 발생) , find() : 찾는 문자열의 인덱스(없으면 -1 반환)

# example1 (lower부터 replace까지)

python = "python is Amazing"

print(python.lower()) # 전체 소문자로 변환
print(python.upper()) # 전체 대문자로 변환
print(python[0].islower()) # 소문자 확인
print(python[1:3].isupper()) # 대문자 확인
print(python.replace("python", "Java")) # python을 Java로 변환

# example2 (index와 find)
# 형식은 index(찾는 문자, 시작 인덱스, 종료 인덱스) , find(찾는 문자, 시작 인덱스, 종료 인덱스)

find = python.find("n") # 처음 발견한 n의 인덱스
print(find) # 'python'에서 n(인덱스 5)
find = python.find("n", find + 1) # 인덱스 6 이후부터 처음 발견한 'n'의 인덱스
print(find) # 'is Amazing'에서 n(인덱스 15)
find = python.find("Java") # Java가 없으면 -1을 반환(출력)한 후 프로그렘 수행
print(find)

index = python.index("n") # 처음 발견한 n의 인덱스
print(index) # 'python'에서 n
index = python.index("n", index + 1) # 인덱스 6 이후부터 처음 발견한 n의 인덱스
print(index) # 'is Amazing'에서 n
# index = python.index("n", 2, 6) - 인덱스 2부터 6 직전까지 처음 발견한 n의 인덱스
# print(index) - 'thon'에서 n(인덱스 5)


# example3 (count와 len) - len은 len(문자열 또는 변수) 형태로 사용

print(python.count(python))
print(python.count("n"))
print(python.count("v"))

print(len(python)) # 공백까지 포함하여 17

print(len(python) - python.count(" ")) # 공백을 포함하지 않고 쓸땐 렌코드에 카운트로 공백을 세서 뺸다