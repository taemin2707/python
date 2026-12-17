# with 문을 사용하면 기존에 파일을 open() 함수로 열고 나면 반드시 close() 함수로 닫아야한다는 부담을 해소시켜줍니다.
# 형식은 with 작업 as 변수명:
#           실행할 명령1
#           실행할 명령2 ... 입니다.
# with 뒤에 작업 위치에 open() 함수가 들어가고 open() 함수로 열린 파일은 as 뒤에 있는 변수명으로 접근이 가능합니다.

# example1

import pickle

with open("profile.pickle", "rb") as profile_file:
    print(pickle.load(profile_file))

# 이번엔 study.txt라는 텍스트 파일을 쓰기 모드로 열고 파일을 study_file이라는 변수에 담아보겠습니다.

with open("study.txt", "w") as study_file:
    study_file.write("파이썬을 열공하고 있어요.")

# 실행하면 study.txt 파일만 생성되고 아무것도 출력되지않습니다. 이때도 with 문으로 파일을 읽기 모드로 읽어보겠습니다.

with open("study.txt", "r") as study_file:
    print(study_file.read())

# 이렇게 with 문을 사용하면 코드도 간결해지고 매번 close() 함수를 호출해야하던 번거로움도 사라집니다.