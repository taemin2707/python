def say_hello(to):
    print(f"안녕, {to}?")

def say_goodbye(to):
    print(f"또 만나, {to}!")

# 테스트용 코드
if __name__ == "__main__":
    name = input("이름을 입력해주세요 : ")
    say_hello(name)
    say_goodbye(name)