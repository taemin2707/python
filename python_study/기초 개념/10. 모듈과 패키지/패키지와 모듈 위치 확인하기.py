# 패키지나 모듈을 문제없이 사용하려면 그것들의 위치를 미라 알아두어야합니다.
# 먼저 모듈의 위치를 확인하는 방법은 파이썬에서는 getfile() 함수를 사용하여 위치를 확인할 수 있습니다.
# getfile() 함수는 inspect라는 모듈에 속하므로 먼저 inspect 모듈을 import 해야합니다.

# example1 - random 모듈 경로 확인

import inspect
import random

print(inspect.getfile(random)) # random 모듈 위치 경로

# 이렇게 random의 모듈 위치 경로를 확인할 수 있습니다.
# 이번에는 직접 만든 travel 패키지의 thailand 모듈이 어느 경로에 있는지 확인해보겠습니다.

import inspect
from travel import thailand

print(inspect.getfile(thailand))

# 패키지 안에 있는 모듈도 이렇게 호출하였습니다.
