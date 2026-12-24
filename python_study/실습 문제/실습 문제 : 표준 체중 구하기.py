# 아래 조건을 충족하는 표준 체중을 구하는 프로그램을 작성하세요.
# 표준 체중 : 키에 따른 평균 체중

# 성별에 따른 표준 체중 공식 
# 남자 : 키(m) * 키(m) * 22
# 여자 : 키(m) * 키(m) * 21

# 조건
# 1. 표준 체중은 별도의 함수로 계산한다. 단, 키는 미터(m) 단위로 받는다.
# 함수명 - std_weight / 전달값 - 키(height), 성별(gender)
# 2. 실행결과에서 표준 체중은 소수점 이하 둘째 자리까지 표시한다.

# 사용자의 성별과 키 정보 받기
height = float(input("키를 입력해주세요 : "))
gender = input("성별을 입력해주세요 : ")

def nomal_height(h):
    if h > 3:
        return h / 100
    return h        
        

# 성별에 따른 표준 체중 구하기
def std_weight(height, gender):
    m_height = nomal_height(height)
    if gender in ["남성", "남자"]:
        nl_weight = m_height * m_height * 22
    elif gender in ["여성", "여자"]:
        nl_weight = m_height * m_height * 21
    else:
        print("남성 혹은 여성 중 알맞은 성별을 입력해주세요.")
        return None
    
    return nl_weight

# 출력하기
result = std_weight(height, gender)

if result is not None:
    print(f"키 {nomal_height(height)}의 {gender}의 표준 체중은 {result:.2f}입니다.")