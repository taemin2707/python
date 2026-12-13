# 함수에는 전달값, 동작, 반환값이라는 3가지 요소가 있다. 그렇지만 전달값과 변환값은 함수의 필수요소는 아니다.
# 그래서 전달값과 변환값이 있는 함수도 존재하고 없는 함수도 존재가 가능학다.
# 일전에 def함수에서 둘다 없는 형식을 보여주었으니 둘다 존재하는 형식을 보여주겠다.
# def 함수명(전달값1, 전달값2, 전달값3, .....):
#     실행할 문장1
#     실행할 문장2 ....
#     return 반환값

# exmaple1

from datetime import datetime

now = datetime.now()
now = str(now)
dot_now = now.index(".")
now = now[:dot_now]
year_now = now.index(" ")
now = now[year_now + 1:]
hour = int(now[:2])
minute = int(now[3:5])


def open_account():
    print("새로운 계좌를 개설합니다.")

open_account() 

balance = 0 # 초기 잔액

balance = int(input("당신의 잔액을 입력해 주세요 : "))
# 이떄 여기서 balance와 money같이 전달값을 받는 함수는 매개변수라고 한다. 이 둘은 함수안에서만 사용이 가능하다. 

# 입금------------------------------------------

def deposit(balance, money): # 입금 처리 필수
    print(f"{money}원을 입금했습니다. 잔액은 {balance + money}원 입니다.")
    return balance + money # 입금 후 잔액 정보 전환 / 바깥에서 꺼내주어

# 출금------------------------------------------

def withdraw(balance, money):
    commission = int(money * 0.25)

    is_after_hour = (hour > 20 or (hour == 20 and minute >= 30) or hour < 7 or (hour == 7 and minute <= 30) )
    if is_after_hour:
        total = money + commission
        if balance >= total:
            check = input(f"업무 시간 외 출금으로 출금 시 수수료 {commission}원이 차감됩니다. 출금하시겠으면 yes를 입력해주세요. ")
            if check == "yes":
                balance -= total 
                print(f"수수료 {commission}원이며, 잔액은 {balance}원 입니다. ")
        else:
            print(f"수수료 포함 잔액이 부족합니다. 잔액은 {balance}원 입니다.")
    else:
        if balance >= money:
            balance -= money
            print(f"{money}원을 출금하였습니다. 잔액은 {balance}원 입니다.")
        else:
            print(f"잔액이 부족합니다. 잔액은 {balance}원 입니다.")
    return balance
            

    

choose = input("\n입금 기능은 1번 출금 기능은 2번입니다. 원하시는 기능을 입력하세요 : ")

if choose == "1":
    in_cash = int(input("입금하실 금액을 입력해 주세요 : "))
    balance = deposit(balance, in_cash)
elif choose == "2":
    out_cash = int(input("출금하실 금액을 입력해주세요 : "))
    balance = withdraw(balance, out_cash)


# 고쳐야 할 점
# 1. 코드가 너무 비효율적임 - 코드를 생략하거나 줄일 수 있도록 공부하기.
# 2. 사용자 정의 함수가 외부 변수에 의존함 - 시간같은 경우엔 프로그램을 켠 시점의 시간으로 고정되어 시간이 지나도 판정이 안바뀜. 시간 확인은 함수 안에
# 3. 입력값 검증(예외 처리) 전무 - 음수 입력 버그와 피드백 누락을 생각하지않음. !확인필수!
# 4. 의미 없는 코드나 오타가 많음! 줄여야함!