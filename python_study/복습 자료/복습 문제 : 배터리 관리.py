# 주어진 조건에 맞게 배터리 잔량에 따라 스마트폰 배터리를 관리하는 프로그램을 만들어 보세요.

# 조건
# 1. save_battery라는 이름으로 변수를 만든다.
# 2. 함수에서는 배터리 잔량 정보인 level을 전달값으로 받으며, 별도의 반환값은 없다.
# 3. 함수를 호출하면 배터리 잔량을 출력한 뒤 잔량에 따라 동작을 수행한다.
#    이떄 함수 안에 적절한 예외 처리를 해서 프로그램이 비정상적으로 종료되지 않게 한다.
# 4. 배터리 잔량에 따른 동작은 다음과 같다.
#    잔량 30% 초과 : 일반 모드
#    잔량 5% 초과, 30% 이하 : 절전 모드
#    잔량 5% 이하 : 종료(오류 발생)
# 5. 배터리 잔량이 5% 이하이면 종료 메시지를 담은 Exception 객체를 생성헤 오류를 발생시키고,
#    오류를 처리하는 곳에서 메시지가 출력되도록 한다.

class Empty_Battery(Exception):
    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return "[오류 코드 001 : 배터리 부족]" + self.msg

class under_zero(Exception):
    def __str__(self):
        return "[오류 코드 002 : 음수 입력]"

class over_battery(Exception):
    def __str__(self):
        return "[오류 코드 003 : 배터리 잔량 오버]"

def save_battery(level):
    if level < 0:
        raise under_zero()
    elif level > 100:
        raise over_battery()

    try:    
        print(f"배터리 잔량 : {level}")
        if level > 30:
            print("일반 모드를 사용합니다.")
        elif level > 5:
            print("절전 모드를 사용합니다.")
        else:
            raise Empty_Battery("배터리가 부족하여 스마트폰을 종료합니다.")
    except Empty_Battery:
        raise

while True:
    try:
        level = int(input("배터리 잔량을 입력해주세요 : "))
        save_battery(level)
        break

    except ValueError:
        print("숫자만 입력해 주세요.")
    except under_zero as err:
        print(err)
    except Empty_Battery as err:
        print(err)
        break
    except over_battery as err:
        print(err)