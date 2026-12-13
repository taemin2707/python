# 탈출 문자 : 역슬래쉬(\)와 특정 문자를 함꺠 사용하여 원하는 동작을 수행하는 방법이다.

# example1

print("백문이 불어일견\n백견이 불여일타")

# \'와 \" : 문자열 사이에 ' 또는 "를 넣을떄 필요한 것

# example2

print("저는 \"호날두\"입니다.")
print("저는 \'호날두\'입니다.")

print('저는 \"호날두\"입니다.')
print('저는 \'호날두\'입니다.')

# \\ : 폴더 혹은 파일의 전체 경로를 출력할때 필요함,
#  문자열 앞에 r을 붙이는 방법또한 존재

# example3

print("C:\\User\\Ronaldo\\Desktop\\G.O.A.T")

print(r"C:\User\Ronaldo\Desktop\G.O.A.T")

# \r : 커서를 맨 앞으로 이동, \b : 키보드 백스페이스와 같이 앞 글자 하나 삭제 (비파괴 백스페이스라 이후 오는 글자를 덮어쓰는 구조)
# \t : tap과 같이 여러 칸을 띄어 쓰는 역할

# example4

print("Red Apple\rpine") # 맨앞으로 이동
print("Redd\bApple") # 비파괴 백스페이스
print("Red\tApple") # 띄어쓰는 역할 (크기는 8칸이지만 탭 크기는 에디터 설정에서 변경가능) 

print("Banana\b\b\b\b\b\bApple") # 비파괴 백스페이스기에 apple뒤에 a가 붙음