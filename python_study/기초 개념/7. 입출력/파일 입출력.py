# 파이썬으로 직접 파일을 만들고 파일을 불러오는 법을 배우도록 하겠습니다.

# 1. 파일 열고 닫기 / open(), close()
# open()함수는 파일을 열 떄 사용합니다. 형식은 open("파일명", "모드", encoding="인코딩 형식")
# 파일명은 열어볼 파일의 이름, 모드는 파일을 어떤방식으로 여는지를 의미하고, 인코딩(encoding)은 파일 내용에 담긴 문자 표시와 관련된 것입니다. 
# 값을 utf8로 설정하면 한글을 포함한 파일을 사용할 떄도 문제없습니다.
# 모드는 총 3가지로 다음과 같습니다.
# r = 읽기(read) : 파일 내용을 읽어 오기 위한 모드
# w = 쓰기(write) : 파일에 내용을 쓰기 위한 모드, 같은 이름의 파일이 있으면 해당 파일을 덮어 써서 기존 내용은 삭제됨
# a = 이어쓰기(append) : 파일에 내용을 쓰기 위한 모드, 같은 이름의 파일이 있으면 기존 내용 끝에 이어서 씀

# example1 - score.txt 파일을 쓰기 모드로 열기

score_file = open("score.txt", "w", encoding="utf8")
print("수학 : 0", file=score_file)
print("영어 : 50", file=score_file)
score_file.close() # score.txt 파일 닫기

# 실행 결과를 터미널이 아닌 파일에 출력합니다. 또한 파일 쓰기를 완료한 후에는 반드시 파일을 닫아줘야합니다. 닫지 않으면 여러 오류가 생길 수 있습니다.

# example2 - 파일 쓰기 - score.txt 파일에 이어 쓰기모드로 열기

score_file = open("score.txt", "a", encoding="utf8")
# wirte() 함수는 줄 바꿈이 없으므로 \n 추기
score_file.write("과학 : 60\n")
score_file.write("코딩 : 100\n")
score_file.close() 

# write() 함수는 print() 함수와 다르게 줄 바꿈을 하지않음으로 문장끝에 줄 바꿈을 하고싶다면 수동으로 넣어줘야만 합니다.

# example3 - 파일 읽기 - read(), readline(), readlines()

# score.txt 파일을 읽기 모드로 열기
score_file = open("score.txt", "r", encoding="utf8")
print(score_file.read()) # 파일 전체 읽어 오기
score_file.close()

# 파일을 그대로 읽어와서 터미널에 출력해줍니다. 이때 파일을 한번에 모두 읽어 올 수도, 한 줄씩 끝어 읽어 올 수도 있습니다. 이때는 readline() 함수를 사용합니다. 

score_file = open("score.txt", "r", encoding="utf8")
print(score_file.readline(), end="") # 한 줄씩 읽어 오고 커서는 다음줄로 이동
print(score_file.readline(), end="") # end 값을 설정해 줄 바꿈 중복 수행 방지
print(score_file.readline(), end="")
print(score_file.readline(), end="")
score_file.close()

# 대부분은 파일을 열어보기 전까지 총 몇줄인지 알수없습니다. 그럴때 while 문을 사용해 파일에 내용이 남아 있는 동안 반복해서 읽어 올 수 있습니다.

score_file = open("score.txt", "r", encoding="utf8")

while True:
    line = score_file.readline()
    if not line: # 더 이상 불러올 내용이 없으면
        break # 반복문 탈출
    print(line, end="") # 읽어 온 내용 출력

score_file.close()

# 비슷한 방법으로 파일 내용을 한번에 불러와서 리스트에 저장해 두고 리스트를 반복하면서 내용을 출력 할 수도 있습니다.
# 이때는 readlines() 함수를 사용합니다. 반복 대상이 리스트이므로 while 문 보다는 for 문을 사용하는것이 더 효율적입니다.

score_file = open("score.txt", "r", encoding="utf8")

lines = score_file.readlines() # 파일에서 모든 줄을 읽어 와 리스트 형태로 저장
for line in lines: # lines에 내용이 있을 때까지
    print(line, end="") # 읽어 온 내용 출력

score_file.close()

# 정리하면 다음과 같습니다.
# read() - 파일 내용 한꺼번에 읽어 오기
# readline() - 파일 내용을 한 줄씩 읽어 오기
# readlines() - 파일 내용을 줄 단위로 나뉜 리스트 형태로 한꺼번에 읽어 오기