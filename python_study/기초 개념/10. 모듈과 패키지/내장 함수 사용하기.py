# 파이썬에서 내장 함수는 별도로 import하지 않고 사용할 수 있는 함수입니다.
# 사용자에게 입력받을떄 사용하는 input() 함수도 내장 함수 중 하나입니다.
# 내장 함수를 이용해 간단한 코드를 작성해 보겠습니다.

# example1

language = input("어떤 언어를 좋아하세요? ")
print(f"{language}는 아주 좋은 언어입니다!")

# 내장 함수인 input() 함수를 사용하기 위해 별도로 해야하는 일 없이 잘 출력됩니다.
# 내장 함수의 종류는 input() 함수 외에도 종류가 많습니다. 그중 하나인 dir() 함수를 사용해 보겠습니다.
# dir() 함수는 어떤 객체를 전달값으로 넘기면 이 객체가 어떤 변수와 함수를 가지고 있는지 알려 줍니다.
# 만약 전달값으로 아무것도 넣지 않으면 현재 소스 코드 안에서 사용할 수 있는 모듈 또는 객체를 출력합니다.
# 비교하기 위해 아무것도 import하지 않았을 때와 random,pickle 모듈을 import했을 때 dir() 함수의 실행결과를 확인해 보겠습니다.

# example 2 - 1

print(dir())
import random # random 모듈 가져다 쓰기
print(dir())
import pickle # pickle 모듈 가져다 쓰기
print(dir())

# 실행해 보면 처음에는 기본값만 출력되고 random 모듈을 import한 후에는 random 모듈을,
# pickle 모듈을 import한 후에는 pickle 모듈까지 출력합니다.
# 이번에는 random 모듈을 직접 전달값으로 설정해 보겠습니다.

# example 2 - 2 : 모듈

print(dir(random))

# 결과로 random 모듈 안에 있는 모든 것을 출력합니다. (randint, random, randrange, sample, shuffle ...)
# 이번에는 모듈이 아닌 리스트 자료구조를 하나 만들어서 확인해 보겠습니다.

# example 2 - 3 : 리스트

lst = [1, 2, 3]
print(dir(lst))

# 실행하면 리스트에서 사용할 수 있는 변수와 함수 목록이 나옵니다. (append, clear, count, extend, index, reverse, sort ...)
# 이번에는 더 기본적인 문자열 변수를 하나 만들어서 확인해 보겠습니다.

# example 2 - 4 : 문자열 변수

name = "Jim"
print(dir(name))

# 실행하면 훨씬 다양한 내용이 출력됩니다. (find, upper, lower ...)

# 이와 관련해서 파이썬의 내장 함수에 관해 더 자세히 알고 싶다면 구글에서 파이썬 내장 함수 소개 패이지에 접속하는것을 추천드립니다.