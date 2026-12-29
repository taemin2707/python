# 영어 문장을 첫 번째 글자는 대문자로, 나머지 글자는 모두 소문자로 변환하는 프로그램을 작성하세요.

e_lan = input("영어 문장을 입력해주세요 : ").strip()

if e_lan:
    result = e_lan[0].upper() + e_lan[1:].lower()
    print(result)
else:
    print("입력된 문장이 없습니다.")