# 복합 연산은 대입 연산과 산술 연산을 동시에 수행하는 연산자입니다.
# 복합 연산자는 변수에 값을 대입할 때, 기존 값에 대해 산술 연산을 수행한 후 그 결과를 다시 변수에 대입합니다.

# 복합 연산자 종류
# a += b 는 a = a + b 와 동일합니다.
# a -= b 는 a = a - b 와 동일합니다.
# a *= b 는 a = a * b 와 동일합니다.
# a /= b 는 a = a / b 와 동일합니다.
# a %= b 는 a = a % b 와 동일합니다.
# a **= b 는 a = a ** b 와 동일합니다.
# a //= b 는 a = a // b 와 동일합니다.

# example
number = 2 + 3 * 4
print(number)
# number = number + 2
# print(number)
number += 2 # number = number + 2 와 동일합니다.
print(number)