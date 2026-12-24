# 치킨 가게에서 손님들의 대기 시간을 줄이고자 자동 주문 프로그램을 만들었습니다.
# 주어진 조건과 코드를 확인하고 적절한 예외 처리 구문을 추가하세요.
# 조건
# 1. 1보다 작거나 숫자가 아닌 입력값이 들어올 떄는 ValueError로 처리합니다. - 실행 결과 : 값을 잘못 입력했습니다.
# 2. 대기 손님이 주문할 수 있는 최대 주문량은 10마리로 제한합니다.
# 3. 치킨 소진 시 오류(SoldOutError)를 발생시키고 프로그램을 종료합니다. - 실행 결과 : 재료가 소진돼 더 이상 주문을 받지 않습니다.

# 작성 시작
class SoldOutError(Exception):
    def __init__(self, overbuy):
        self.overbuy = overbuy

    def __str__(self):
        return self.overbuy
        
try:
    chicken = 10 # 남은 치킨 수
    waiting = 1 # 대기번호, 1부터 시작

    while True:
        print(f"[남은 치킨: {chicken}]")
        order = int(input("치킨을 몇 마리 주문하시겠습니까? "))
        if order < 1:
            raise ValueError
        if order > 10:
            print("한번에 최대 10마리까지만 주문이 가능합니다.")
            continue

        if order > chicken:
            raise SoldOutError("재료가 소진돼 더 이상 주문을 받지 않습니다.")
        
        print(f"[대기번호 {waiting}] {order}마리 주문했습니다.")
        waiting += 1
        chicken -= order

except ValueError:
    print("값을 잘못 입력했습니다.")
except SoldOutError as err:
    print(err)
