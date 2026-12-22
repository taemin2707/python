# 지금까지 배운 클래스 내용을 바탕으로 실제 플레이하는 것처럼 텍스트 기반 게임을 완성해보겠습니다.

# 1. 먼저 Unit 클래스부터 살펴보갰습니다.
# 1-1. 유닛을 생성할때 __init__() 생성자에 print() 문을 추가해 어떤 유닛을 생성하였는지 안내 문구를 출력해보겠습니다.
# 1-2. move() 메서드에서 유닛 이동 안내 문구를 출력하도록 만들겠습니다.
# 1-3. 일반 유닛과 공격 유닛을 나누어 클래스를 생성하도록 하겠습니다.

# 일반 유닛
class Unit:
    def __init__(self, name, hp, speed):
        self.name = name
        self.hp = hp
        self.speed = speed
        print(f"{name} 유닛을 생성하였습니다.") # 안내 문구 출력

    def move(self, location):
        print(f"{self.name} : {location} 방향으로 이동합니다. [속도 {self.speed}]")

    def damaged(self, damage):
        print(f"{self.name} : {damage}만클의 피해를 입었습니다.")
        self.hp -= damage
        print(f"{self.name} : 현재 체력은 {self.hp}입니다.")
        if self.hp <= 0:
            print(f"{self.name} : 파괴되었습니다.")

# 공격 유닛
class AttackUnit(Unit):
    def __init__(self, name, hp, damage, speed):
        Unit.__init__(self, name, hp, speed)
        self.damage = damage

    def attack(self, location):
        print(f"{self.name} : {location} 방향 적군을 공격합니다.")

# 공중 유닛
class Flyable:
    def __init__(self, flying_speed):
        self.flying_speed = flying_speed

    def fly(self, name, location):
        print(f"{name} : {location} 방향으로 날아갑니다. [속도 {self.flying_speed}]")

# 공중 공격 유닛
class FlyableAttackUnit(AttackUnit, Flyable):
    def __init__(self, name, hp, damage, flying_speed):
        AttackUnit.__init__(self, name, hp, damage, 0)
        Flyable.__init__(self, flying_speed)

    def move(self, location):
        self.fly(self.name, location)

# 2. 이제 유닛의 틀을 잡았으니 세부 유닛 클래스를 제작하도록 하겠습니다.
# 2-1. 세부 유닛은 보병, 탱크, 전투기 유닛들이 있습니다.
# 2-2. 세부 유닛을 생성할떄 각각 고유한 스킬 혹은 능력을 설정해두겠습니다.

# 보병 유닛 - 체력 40, 공격력 5, 이동 속도 1, 스킬 : 강화제
class soldier(AttackUnit):
    def __init__(self):
        AttackUnit.__init__(self, "보병", 40, 5, 1)

    # 강화제 : 일정 시간 동안 이동 속도와 공격 속도 증가, 체력 10 감소
    def booster(self):
        if self.hp > 10:
            self.hp -= 10 # 체력 10 소모
            print(f"{self.name} : 강화제를 사용합니다. (hp 10 감소)")
        else:
            print(f"{self.name} : 체력이 부족해 기술을 사용할 수 없습니다.")

# 탱크 유닛 - 체력 150, 공격력 35, 이동 속도 1, 업그레이드 후 시즈 모드 사용 가능 (공격력 2배, 이동 불가)
class Tank(AttackUnit):
    siege_developed = False # 시즈 모드 업그레이드 여부, 클래스 변수로 정의

    def __init__(self):
        AttackUnit.__init__(self, "탱크", 150, 35, 1)
        self.siege_mode = False # 시즈 모드 해제 상태, 인스턴스 변수로 정의

    # 시즈 모드 설정
    def set_siege_mode(self):
        if Tank.siege_developed == False: # 시즈 모드 업그레이드 없을 시 반환
            return

        # 일반 모드에서 시즈 모드로
        if self.siege_mode == False:
            print(f"{self.name} : 시즈 모드로 전환합니다.")
            self.damage *= 2
            self.siege_mode = True
        #시즈 모드에서 일반 모드로
        else:
            print(f"{self.name} : 시즈 모드를 헤제합니다.")
            self.damage //= 2
            self.siege_mode = False

# 전투기 유닛 - 체력 80, 공격력 20, 공중 이동 속도 5, 스킬 : 은폐
class Stealth(FlyableAttackUnit):
    def __init__(self):
        FlyableAttackUnit.__init__(self, "전투기", 80, 20, 5)
        self.cloaked = False # 은폐 모드 헤제 상태, 인스턴스 변수로 정의

    def cloaking(self):
        # 은폐 모드에서 일반 모드로
        if self.cloaked == True:
            print(f"{self.name} : 은폐 모드를 헤제합니다.")
            self.cloaked = False
        # 일반 모드에서 은폐 모드로
        else:
            print(f"{self.name} : 은폐 모드를 설정합니다.")
            self.cloaked = True

# 3. 게임이 작동하는데 필요한 클래스들은 다 작성하였으니 지금까지 만든 클래스들을 사용해 게임을 실행해 보도록 하겠습니다.
# 3-1. 게임 시작부터 종료까지의 동작은 순차적으로 게임 시작, 유닛 생성, 전군 1시 방향으로 이동, 탱크 시즈 모드 개발
# 공격 준비, 전군 1시 방향 공격, 전군 피해, 게임 종료입니다.
# 3-2. 게임을 도중에 종료할 수 있는 명령어도 따로 만들어 두겠습니다.
# 생성된 유닛을 각각 이동하려면 코드가 길어지니 한번에 처리할 수 있도록 리스트로 관리해두겠습니다.

# 1 - 게임 시작과 유닛 생성

# 게임 시작
def game_start():
    print("[알림] 새로운 게임을 시작합니다.")

# 게임 종료
def game_over():
    print("Player : Good Game")
    print("[Player] 님이 게임에서 퇴장하였습니다.")

# 게임 시작
game_start()

# 보병 3기 생성
so1 = soldier()
so2 = soldier()
so3 = soldier()

# 탱크 2기 생성
ta1 = Tank()
ta2 = Tank()

# 전투기 1기 생성
st1 = Stealth()

# 유닛 일괄 관리(생성된 모든 유닛 추가)
attack_units = []
attack_units.append(so1)
attack_units.append(so2)
attack_units.append(so3)
attack_units.append(ta1)
attack_units.append(ta2)
attack_units.append(st1)

# 2 - 전군 이동과 탱크 시즈 모드 개발

# 전군 이동
for unit in attack_units:
    unit.move("1시")

# 탱크 시즈 모드 개발
Tank.siege_developed = True
print("[알림] 탱크의 시즈 모드 개발이 완료됐습니다.")

# 3 - 공격 준비와 전군 공격
# 3 - 1 리스트로 관리되는 유닛들의 서로 다른 기술 사용을 위해 isinstance() 함수로 구분

# 공격 모드 준비(보병 : 강화제, 탱크 : 시즈 모드, 전투기 : 은폐 모드)
for unit in attack_units:
    if isinstance(unit, soldier): # soldier 클래스의 인스턴스이면 강화제
        unit.booster()
    if isinstance(unit, Tank): # Tank 클래스의 인스턴스이면 시즈 모드
        unit.set_siege_mode()
    if isinstance(unit, Stealth): # Stealth 클래스의 인스턴스이면 은페 기능
        unit.cloaking()

# 전군 공격
for unit in attack_units:
    unit.attack("1시") 

# 4 - 전군 피해와 게임 종료

from random import randint

# 전군 공격
for unit in attack_units:
    unit.attack("1시")

# 전군 피해
for unit in attack_units:
    unit.damaged(randint(5, 20))

# 게임 종료
game_over()