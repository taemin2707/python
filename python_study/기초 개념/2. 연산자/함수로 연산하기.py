# 숫자 처리 함수
# abs() : 절대값을 반환하는 함수
# pow(a, b) : a의 b제곱을 반환하는 함수
# round(x, d) : x를 소수점 d자리까지 반올림하여 반환하는 함수
# max(a, b, c, ...) : 여러 값 중 가장 큰 값을 반환하는 함수
# min(a, b, c, ...) : 여러 값 중 가장 작은 값을 반환하는 함수

# math 모듈 - 수학 관련 함수들을 제공하는 모듈 [ 중요! ]
# import math : math 모듈을 불러오는 명령어 - math 모듈을 사용하기 위해서는 반드시 import math를 먼저 작성해야 합니다.
# floor( ) : 내림
# ceil( ) : 올림
# sqrt( ) : 제곱근

# example
from math import * # math 모듈의 모든 함수를 불러옵니다.

# import만 사용하면 math.floor()와 같이 math.을 붙여야 하지만, 
# from math import *를 사용하면 floor()와 같이 math.을 생략할 수 있습니다.
result = floor(4.99)
print(result)
result = ceil(3.14)
print(result)
result = sqrt(16)
print(result) 

#  *를 사용하면 math 모듈의 모든 함수를 불러오지만,
#  특정 함수만 불러오고 싶다면 from math import floor, ceil, sqrt  

# 난수 생성
# random 모듈 - 무작위로 숫자를 생성하는 함수들을 제공하는 모듈 [ 중요! ]
# random() : 0.0 이상 1.0 미만의 임의의 실수를 반환하는 함수
# int(random() * n) : 0 이상 n 미만의 임의의 정수를 반환하는 함수
# int(random() * n) + m : m 이상 n 미만의 임의의 정수를 반환하는 함수
# randrange(a, b) : a 이상 b 미만의 임의의 정수를 반환하는 함수
# randint(a, b) : a 이상 b 이하의 임의의 정수를 반환하는 함수
# 중복 되지 않는 난수를 생성하고 싶다면 random.sample(range(a, b), n) 함수를 사용하면 됩니다.