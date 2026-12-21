# 미리 구조를 잡아두고 코드를 뼈대만 먼저 작성했을때, 의도적으로 아무 처리도 안할때,
# 빈 분기를 처리할떄 파이썬에선 주로 pass를 사용한다. 기능은 대체로 아무것도 안하고 일단 그냥 넘어간다입니다.
# 예로 건물 유닛을 만들며 설명하도록 하겠습니다.

# example1

# 일반 유닛
class Unit:
    def __init__(self, name, hp, speed): # speed 추가
        self.name = name
        self.hp = hp
        self.speed = speed # 지상 이동 속도
    # move 추가
    def move(self, location): # 이동 동작 정의
        print("[지상 유닛 이동]")
        print(f"{self.name} : {location} 방향으로 이동합니다. [속도 {self.speed}]")

# 건물 유닛
class BuildingUnit(Unit):
    def __init__(self, name, hp, location):
        pass

# 보급고 : 건물 유닛, 1개 건물 유닛 = 8유닛
supply_depot = BuildingUnit("보급고", 500, "7시") # 체력 500, 생성 위치 7시

# 이렇게 __init__() 생성자의 세부 내용을 비워놓아도 supply_depot 객체가 오류 없이 잘 생성됩니다.
# pass때문에 생성자는 완성되지 않았지만 완성된 것처럼 보입니다.
# 다른 예로도 pass를 사용할 수 있습니다.

# example2
def game_start():
    print("[알림] 새로운 게임을 시작합니다.")

def game_over():
    pass

game_start()
game_over()
