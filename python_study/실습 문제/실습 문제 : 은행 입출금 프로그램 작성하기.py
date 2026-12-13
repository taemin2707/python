# 아래 조건에 맞게 입출금 프로그램을 작성하세요.
# 조건1. 사용자가 잔액을 입력할 수 있게 작성하세요.
# 조건2. 20:30 ~ 07:30 까지는 은행 업무 외 시간임으로 출금또는 입금 시 수수료가 붙습니다.
# 조건3. 사용자가 은행 업무 외 시간에 출금 시 수수료와 잔액을 고지하고 다시 출금을 할껀지 확인하세요.

from datetime import datetime 

# 잔액 입력

def error_del(money):
    remove = money.find("원")
    if remove >= 0:
         money = money[:remove]
    if int(money) < 0:
        print("금액 입력 오류입니다.")
        exit()
    money = int(money)
    return money
 
balance = error_del(input("잔액을 입력해주세요. "))

# 시간 확인
def check_time():
    now = datetime.now()
    all_minute = now.hour * 60 + now.minute # 시간과 분을 따로 계산하면 복잡하니 분으로 바꾸어서 한번에 계산
    return all_minute >= (20 * 60 + 30) or all_minute <= (7 * 60 + 30)

# 수수료 정의
COMMISION_DATA = 0.25

# 입금 처리
def deposit(balance, money):
    if check_time():
        commision = int(money * COMMISION_DATA)
        t_in_money = money - commision
        permission = input(f"은행 업무 외 시간임으로 수수료 {commision}원이 차감됩니다.\n입금을 계속하려면 확인을 입력해주세요. [ 잔액 : {balance} ]\n ")
        if permission == "확인":
            balance += t_in_money
            print(f"{t_in_money}원 입금이 완료되었습니다. 잔액은 {balance}원 입니다.")
        else:
            print("입금을 취소합니다.")
            return balance
    else:
        balance += money
        print(f"{money}원 입금이 완료되었습니다. 잔액은 {balance}원 입니다.")
    return balance

# 출금 처리
def withdrawal(balance, money):
    if check_time():
        commision = int(money * COMMISION_DATA)
        t_out_money = money + commision
        if t_out_money > balance:
            print(f"잔액이 부족합니다. 잔액 : {balance}원 , 수수료 {commision}")
            return balance
        permission = input(f"은행 업무 외 시간임으로 수수료 {commision}원이 차감됩니다.\n출금을 계속하려면 확인을 입력해주세요. [ 잔액 : {balance} ]\n")
        if permission == "확인":
            balance = balance - t_out_money
            print(f"{t_out_money}원 출금이 완료되었습니다. 잔액은 {balance}원 입니다.")
        else:
            print("출금을 취소합니다.")
    else:
        balance -= money
        print(f"{money}원 출금이 완료되었습니다. 잔액은 {balance}원 입니다.")
    return balance

# 출금, 입금 확인

def check_way(balance):
    way = input("출금, 입금, 종료 중 원하시는 기능을 입력해주세요. ")

    if way == "입금":
        money = input("입금하실 금액을 입력해주세요. ")
        money = error_del(money)
        balance = deposit(balance, money)
    elif way == "출금":
        money = input("출금하실 금액을 입력해주세요. ")
        money = error_del(money)
        if money > balance:
            print(f"잔액이 부족합니다. 잔액 : {balance}원")
        else:
            balance = withdrawal(balance, money)
    elif way == "종료":
        print("프로그램을 종료합니다.")
        exit()
    else:
        print("입금 또는 출금만 입력해주세요.")
    return balance

while True:
    balance = check_way(balance)