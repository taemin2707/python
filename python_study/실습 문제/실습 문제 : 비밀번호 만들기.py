# 사이트별로 비밀번호를 생성하는 프로그램을 작성하세요.
# https://naver.com
# https://daum.com
# https://google.com
# https://youtube.com

# 조건
# 1. https://부분은 제외한다
# 2. 처음 만나는 점(.) 이후 부분도 재외
# 3. 남은 글자 중 처을 세 자리 + 글자 개수 + 글자 내 'e'의 개수 + '!'로 구성한다.

Site = input("생성이 필요한 사이트를 입력하세요 : ")

# 1. https:// 자르기
pw = Site.replace("https://", "")

# 2. 점(.) 이후 문자 자르기
dot_pw = pw.index(".")
pw = pw[:dot_pw]

# 3. 비번 만들기
password = pw[:3] + str(len(pw)) + str(pw.count("e")) + "!" 

# 또는 password = f"{pw[:3]}{len(pw)}{pw.count('e')}!"로도 사용가능!

# 4. 출력하기
print(f"{Site}의 비밀번호는 {password}입니다.")

# 문자 갯수 센뒤 정수변환하여 숫자로 출력할떄 str로 감싸줘야함!! 중요!!