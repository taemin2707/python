# 어느 학교 각 반의 학생들의 인적사항이 정리된 파일이 있습니다.
# 파일 내용을 읽어 와서 각 반의 정보를 출력하는 조건에 알맞는 프로그램을 작성하세요.

# 조건
# 1. 각 반의 텍스트 파일명은 class1.txt, class2.txt로 한다.
# 2. 각 반에 학생들은 2명씩 있다.
# 3. 생성한 파일을 읽어 와서 내용을 각각 빈칸으로 구분해 출력한다.
#    단, 구분을 위해 문자열 함수 중 하나인 split()을 활용한다.
# 4. 한 반의 정보가 끝나는 경우 줄 바꿈을 한뒤 다음 반의 정보를 출력한다.
#    단, 확인을 위해 문자열 함수 중 하나인 endswith()을 활용한다.

# 파일 저장
def save_class_data(filename: str, students: list[dict]):
    with open(filename, "w", encoding="utf-8") as f:
        for s in students:
            f.write(f"{s['이름']} {s['나이']} {s['주소']}\n")


# 정보 입력
def student_data(class_label: str, count: int):
    students = []
    for _ in range(count):
        name = input(f"[{class_label}] 이름 : ")
        age = int(input(f"[{class_label}] 나이 : "))
        home = input(f"[{class_label}] 주소 : ")
        students.append({"이름": name, "나이": age, "주소": home})
    return students

# 정보 출력
def load_print_data(filename: str):
    with open (filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for idx, line in enumerate(lines):
        has_newline = line.endswith("\n")
        tokens = line.strip().split()
        print(" ".join(tokens))

        if idx == len(lines) - 1 and not has_newline:
            print()

    print()

while True:
    choice = input("원하시는 기능을 선택해주세요(입력 / 출력) ")

    if choice == "입력":
        try:
            print("정보를 입력합니다.")
            count_1 = int(input("1반 입력할 인원 수 : "))
            class1_data = student_data("1반", count_1)

            count_2 = int(input("2반 입력할 인원 수 : "))
            class2_data = student_data("2반", count_2)

            save_class_data("class1.txt", class1_data)
            save_class_data("class2.txt", class2_data)

            load_print_data("class1.txt")
            load_print_data("class2.txt")

            break
        except ValueError:
            print("숫자만 입력해주세요.")
    elif choice == "출력":
        print("정보를 출력합니다.")

        load_print_data("class1.txt")
        load_print_data("class2.txt")
            
        break
    else:
        print("입력 또는 출력 기능만 입력해주세요.")
        continue