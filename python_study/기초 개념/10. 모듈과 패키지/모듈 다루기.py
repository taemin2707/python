# 파이썬에서 모듈이란 서로 관련있거나 비슷한 기능을 하는 함수, 클래스등을 담고 있는 파일을 제공하는것입니다.
# 프로그램의 기능을 독립적인 작은 단위로 나우어 모듈화(modularization)시켜 오류를 고치는데 용이하게 사용합니다.
# 파이썬에는 random, math등 수 많은 모듈들이 정의돼 있지만, 이 장에선 새로운 모듈을 직접 만들어 보겠습니다.

# 모듈 만들기
# 현재 모듈과 패키지 파일에 theater_module.py라는 이름으로 파이썬 파일을 만들고 사용해보겠습니다.
# 주의점 : 모듈을 사용할 파일은 서로 같은 경로(같은 폴더)에 있어야합니다.

# 모듈 사용하기
# 모듈을 사용하는 방법은 여러 가지가 있습니다. 먼저 가장 기본적인 import 문을 보겠습니다.
# import 문을 작성할 때는 파일명에서 확장자.py를 제외한 theater_module만 적어 주면 됩니다.
# 모듈에 속한 함수를 사용할 때는 모듈명 뒤에 점(.)을 찍고 나서 함수명을 적습니다.

# example1

import theater_module # 모듈 가져오기

theater_module.price(3) # 3명이 영화를 보러 갔을 때 가격
theater_module.price_morning(4) # 4명이 조조 영화를 보러 갔을 때 가격
theater_module.price_soldier(5) # 군인 5명이 영화를 보러 갔을 때 가격

# 여기서 모듈은 영어 단어 2개로 되어있어 모듈을 사용할 때마다 긴 이름을 적어야해 상당히 비효율적입니다.
# 이럴 때는 as로 모듈에 별명을 붙여 줄 수 있습니다. as를 사용해 movie를 줄여 mv라고 별명을 짓겠습니다.

# example2

import theater_module as mv

mv.price(3)
mv.price_morning(4)
mv.price_soldier(5)

# 이번에는 from ~ import 형식을 사용해 보겠습니다.
# from ~ import 형식은 from 뒤에 모듈명을 적고 모듈에서 가져다 사용할 기능이나 함수를 import 뒤에 적어 주면 됩니다.
# *은 모듈에 __all__ 리스트가 있으면 그 리스트에 적힌 것만, 없으면 밑줄(_)로 시작하지 않는 공개 이름들만 가져옵니다. (실전에선 거의 사용하지 않음)
# from ~ import 문으로 가져온 모듈은 모듈명과 점 부분을 적어 줄 필요 없이 모듈의 함수명만 적으면 되기에 소스 코드의 가독성과 길이 조절에 도움이 됩니다.

# example3

from theater_module import price_soldier, price

price(3)
price_soldier(5)
