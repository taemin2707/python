# 외장 함수는 내장 함수와 달리 반드시 import해야만 프로그램 안에서 사용이 가능합니다.
# 파이썬에서 제공하는 외장 함수는 파이썬 공식 홈페이지의 모듈 인덱스 페이지에 방문하면 자세히 알아볼 수 있습니다. 
# 여기서는 많은 모듈 중 자주 활용하는 몇 가지 모듈을 사용해 보겠습니다.

# 1. 폴더 또는 파일 목록 조회 모듈 (glob)
# glob 모듈은 어떤 경로에 있는 폴더 또는 파일 목록을 조회할 때 사용합니다.
# glob 모듈에는 glob() 함수가 있는데, 파일명 또는 비슷한 형태를 전달하면 해당하는 파일을 조회합니다.
# 확장자가 py인 파일 목록을 출력해 보겠습니다.

# example1

import glob

print(glob.glob("*.py")) 
# *는 모든 것을 지칭할 때 사용하는 와일드카드 문자로 파이썬 파일 확장자인 py와 합치면 확장자가 py인 모든 파일을 의미합니다.

# 실행해 보면 현재 작업 폴더에 존재하는 .py로 끝나는 모든 파일을 출력합니다.
# 하위 폴더까지는 자동으로 탐색하지 않으며, 현재 작업 폴더에 .py가 없으면 빈 리스트 []가 나옵니다.

# 2. 운영체제의 기본 기능 모듈 (os)
# os는 운영체제에서 제공하는 기본 기능 정도로 생각하면 됩니다. 예를 들어, 폴더를 만들거나 삭제하는 기능입니다.
# os 모듈을 import하고 getcwd() 함수를 호출해 보갰습니다. getcwd() 함수는 os 모듈이 속한 함수로, 
# 현재 파이썬 파일을 실행하는 경로 정보를 알려주는 함수입니다. 여기서 cwd는 현재 작업 폴더(current working directory)를 의미합니다.

# example 2 - 1 

import os

print(os.getcwd()) # 현재 작업 폴더 위치(경로)

# 이번에는 폴더를 하나 만들어 보겠습니다. 3가지 함수를 사용하는데, exists() 함수와 makedirs(), rmdir() 함수입니다.
# exists() 함수는 주어진 경로에 해당하는 폴더 또는 파일이 존재하는지 여부를 알려줍니다
# makedirs() 함수는 현재 위치에 폴더를 새로 생성합니다.
# rmdir() 함수는 주어진 전달값과 같은 이름의 폴더를 삭제합니다.

# example 2 - 2

folder = "sample_dir"

if os.path.exists(folder): # 같은 이름의 폴더가 존재한다면
    print("이미 존재하는 폴더입니다.")
    os.rmdir(folder) # 폴더 삭제
    print(folder, "폴더를 삭제했습니다.") # 삭제 문구 출력
else: # 폴더가 존재하지 않으면
    os.makedirs(folder) # 폴더 생성
    print(folder, "폴더를 생성했습니다.")

# os 모듈에는 listdir() 함수도 있습니다.
# glob 모듈의 glob() 함수와 비슷하게 현재 작업 폴더 안에 있는 폴더와 파일 목록을 출력합니다.

# example 2 - 3

print(os.listdir()) # 현재 작업 폴더 안에 폴더와 파일 목록 출력

# 3. 시간 관련 모듈 (time / datedime)
# time 모듈은 시간 관련 함수를 제공합니다.
# 이번에는 현재 시간 정보를 반환하는 localtime() 함수를 호출해보겠습니다.

# example 3 - 1

import time

print(time.localtime())

# 실행해보면 한눈에 알아보기 어렵게 출력됩니다.
# 이럴때에는 time 모듈의 strftime() 함수의 코드를 사용하여 사용자가 원하는 문자열 형태로 시간 정보를 출력할 수 있습니다. 코드는 다음과 같습니다.
# %Y : 연(year)
# %m : 월(month)
# %d : 일(day)
# %H : 시(hour)
# %M : 분(minute)
# %S : 초(second)

# example 3 - 2

print(time.strftime("%Y-%m-%d %H:%M:%S"))

# time과 비슷한 datetime 모듈도 있습니다. 다음과 같이 모듈을 사용해 작성하면 오늘 날짜를 출력할 수 있습니다.

# example 3 - 3

import datetime

print("오늘 날짜는", datetime.date.today())

# datetime 모듈에는 timedelta()라는 함수도 있는데,
# 이 함수를 사용하면 두 날짜 및 시간 사이의 차이를 계산하거나 일정 시간이 경과한 후의 날짜 등을 구할 수 있습니다.

# example 3 - 4

today = datetime.date.today() # 오늘 날짜 저장
td = datetime.timedelta(days=100) # 100일째 날짜 저장
print("파이썬 공부한 지 100일은", today + td) # 오늘부터 100일 후 날짜