# 기본값 사용하기 - 기본으로 세팅한 값, 함수를 호출할 떄 사용할 값을 직접 정의하는것
# example1

def profile (name, age, main_lang):
    print(f"이름: {name}\t나이: {age}\t주 사용 언어: {main_lang}")

profile("유재석", 20, "파이썬")
profile("김태호", 25, "자바")

# 나이와 주 사용 언어가 같다면 본 코드를 사용하여 코드를 생략할 수 있다.

def profile (name, age=17, main_lang="파이썬"):
    print(f"이름: {name}\t나이: {age}\t주 사용 언어: {main_lang}")

profile("유재석")
profile("김태호")

def profile (name, age=21 , main_lang="파이썬"):
    print(f"이름: {name}\t나이: {age}\t주 사용 언어: {main_lang}")

profile("유재석")
profile("김태호", 20)
profile("정준하", 22, "자바")

# 키워드 인자 사용하기 - 함수 호출 시 인자의 이름을 직접 지정하여 값을 전달하는 방법

# example2

def profile (name, age, main_lang): # 키워드 인자 : name, age, main_lang
    print(name, age, main_lang)

profile(name="유재석", main_lang="파이썬", age=20)
profile(main_lang="자바", age=25, name="김태호")

# 이와 같이 키워드 인자를 사용하면 순서에 상관없이 값을 전달할 수 있다. 하지만 키워드 인자를 사용하면 기본값을 사용할 수 없다는 단점이 있다.

# 가변 인자 사용하기 - 서로 다른 갯수의 값을 넣어줄떄 사용하는 인자

# example3

def profile (name, age, lang1, lang2, lang3, lang4, lang5): 
    print(f"이름 : {name}\t나이 : {age}\t", end=" ") # end 매걔변수는 이 문장을 출력하고 나서 바로 밑의 문장을 출력시켜준다.
    print(lang1, lang2, lang3, lang4, lang5)

print("유재석", 20, "Python", "Java", "C", "C++", "C#")
print("김태호", 21, "Kotlin", "Swift", "", "", "")

# 만약 유재석의 프로그래밍 언어가 하나 더 늘어난다면 profile()에 lang6을 일일이 추가해줘야한다. 이런 번거로움을 가리기위해 가변 인자를 사용한다.

def profile (name, age, *language): 
    print(f"이름 : {name}\t나이 : {age}\t", end=" ")
    for lang in language:
        print(lang, end="")
    print()

print("유재석", 20, "Python", "Java", "C", "C++", "C#", "JavaScript")
print("김태호", 21, "Kotlin", "Swift")

