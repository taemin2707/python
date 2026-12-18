# 세 종족 사이에 전쟁을 그린 게임을 제작해 보겠습니다. 이 게임은 유닛(unit)을 최대한 빠르게 많이 만들어 적을 궤멸시키는 것이 목표입니다.
# 세 종족 중 하나의 종족을 선택가능하며 종족은 보병, 탱크, 전투기와 같은 유닛을 생성합니다.

# 보병 제작 - 공격 유닛, 군인, 총을 쏠 수 있음
name = "보병" # 이름
hp = 40 # 체력
damage = 5 # 공격력

print(f"{name} 유닛을 생성하였습니다.")
print(f"체력 {hp}, 공격력 {damage}\n")

# 탱크 제작 - 이동 공격하는 일반 모드, 고정하고 공격하는 시즈 모드(사정거리, 공격력 up)
tank_name = "탱크"
tank_hp = 150
tank_damage = 35

print(f"{tank_name} 유닛을 생성하였습니다.")
print(f"체력 {tank_hp}, 공격력 {tank_damage}")

# 두 유닛을 사용해 공격하는 함수 제작
def attack(name, location, damage):
    print(f"{name} : {location} 방향 적군을 공격합니다. [공격력 {damage}]")

attack(name, "1시", damage) # 보병 공격 명령
attack(tank_name, "1시", tank_damage) # 탱크 공격 명령

# 새로운 탱크 추가
tank2_name = "탱크"
tank2_hp = 150
tank2_damage = 35

print(f"{tank2_name} 유닛을 생성하였습니다.")
print(f"체력 {tank2_hp}, 공격력 {tank2_damage}")

attack(tank2_name, "1시", tank2_damage)

# 이와 같이 코드를 짜면 유닛을 추가할 떄마다 코드를 추가해야합니다. 이런 번거로운 방법을 줄이기 위해 클래스라는 틀을 사용합니다.