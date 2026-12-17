# pickle은 프로그램에서 사옹하는 데이터를 파일 형태로 저장하거나 불러올 수 있게 하는 모듈입니다.
# pickle 모듈로 데이터를 파일에 저장할 때 dump()함수를 사용합니다.
# 형식은 dump(저장할 데이터, 저장할 파일명)입니다.
# 파일의 형태는 큰 틀에선 텍스트와 바이너리 파일로 구분합니다. 파일의 형태에 따라 열기 모드를 구분하여 사용해야 합니다.
# 텍스트 파일은 사람이 읽을 수 있는 글자로 이루어진 파일로 txt 형식으로 저장합니다. 단순한 글자만 저장 가능합니다.
# 바이너리 파일은 컴퓨터가 인식 가능한 이진수(0과1)로 이뤄진 파일로,JPF,PNG,같은 이미지 파일, MP3같은 음악파일, EXE와 같은 실행 파일등이 해당합니다.
# 텍스트(text) - 파일을 텍스트 모드로 열기, 읽기 모드는 rt, 쓰기 모드는 wt와 같이 사용합니다. 택스트 모드는 기본값이므로 t는 생략이 가능합니다.
# 바이너리(binary) - 파일을 바이너리 모드로 열기, 읽기 모드는 rb, 쓰기 모드는 wb와 같이 사용합니다.

# example1

import pickle # pickle 모듈 가져오기

profile_file = open("profile.pickle", "wb") # 바이너리 형태로 저장
profile = {"이름": "스누피", "나이": 30, "취미": ["축구", "골프", "코딩"]}
print(profile)

pickle.dump(profile, profile_file) # profile 데이터를 파일에 저장
profile_file.close()

# 앞에서 만든 파일을 다시 불러올 때는 load() 함수를 사용하고 전달값으론 파일명을 넣습니다.

profile_file = open("profile.pickle", "rb") # 읽어 올 떄도 바이너리 형태 명시
profile = pickle.load(profile_file) # 파일에 있는 경보를 불러와서 profile에 저장

print(profile)
profile_file.close()

# 실행해 보면 저장할 때와 동일한 데이터를 출력합니다.