# 파이썬에서 상속이란 한 클래스의 내용을 다른 클래스가 물려받아 사용하는 것을 뜻합니다.
# 공격 기능이 없는 유닛을 만들때 공격력을 넣어주는것은 비효율적입니다.
# 이번 Unit 클래스를 만들땐 이를 반영하여 제작하겠습니다.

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
    
# 공격력은 damage 인스턴스 변수는 AttackUnit 클래스로 만드므로 삭제함니다.
# 이후 AttackUnit 클래스를 만들며 AttackUnit 클래스에 들어가는
# name,hp 같은 공통 부분을 상속시켜 좀 더 효율적으로 코드를 작성하겠습니다.
# 추가로 상속을 받는 클래스는 자식 클래스, 상속을 주는 클래스는 부모 클래스라고 지칭합니다.

# 공격 유닛
class AttackUnit(Unit): # Unit 클래스 상속
    def __init__(self, name, hp, damage, speed): # speed 추가
        Unit.__init__(self, name, hp, speed) # 부모 클래스의 생성자 호출 / speed 추가
        self.damage = damage

    def attack(self, location):
        print(f"{self.name} : {location} 방향 적군을 공격합니다. [공격력 {self.damage}]")

    def damaged(self, damage):
        print(f"{self.name} : {damage}만큼 피해를 입었습니다.")
        self.hp -= damage
        print(f"{self.name} : 현재 체력은 {self.hp}입니다.")
        if self.hp <= 0:
            print(f"{self.name} : 파괴되었습니다.")

# 다중 상속
# 이번엔 공중 유닛에게만 있는 기능인 비행 기능을 클래스로 만들어 보겠습니다.
# 당연히 비행 기능은 일반 지상 유닛에게는 적용될 수 없기에 별도로 작성하겠습니다.

class Flyable:
    def __init__(self, flying_speed): # 비행 속도
        self.flying_speed = flying_speed

    def fly(self, name, location): # 유닛 이름, 비행 방향
        print(f"{name} : {location} 방향으로 날아갑니다.")

# 여기서 공중 기능을 만들었고 이제 공중 공격 유닛을 위한 클래스를 작성하겠습니다. 
# 공중 공격 클래스는 일전에 만들어둔 Flyable 클래스와 AttackUnit 클래스 2개를 상속할 예정입니다.

# 공중 공격 유닛
class FlyableAttackUnit(AttackUnit, Flyable):
    # 유닛 이름, 체력, 공격력, 비행 속도
    def __init__(self, name, hp, damage, flying_speed):
        AttackUnit.__init__(self, name, hp, damage, 0) # 유닛 이름, 체력, 공격력 / 지상 이동 속도 0으로 추가
        Flyable.__init__(self, flying_speed) # 비행 속도

    def move(self, location): # Unit 클래스의 move() 메서드를 오버라이딩
        print("[공중 유닛 이동]")
        self.fly(self.name, location)

# 이렇게 만든 클래스로 요격기라는 공중 공격 유닛을 만들어 보겠습니다.

# 요격기 : 공중 공격 유닛, 미사일 여러 발을 한 번에 발사
# 유닛 이름, 체력, 공격력, 비행 속도 
interceptor = FlyableAttackUnit("요격기", 200, 6, 5)
interceptor.fly(interceptor.name, "3시") # 3시 방향으로 이동

# 메서드 오버라이딩(메서드 재정의, method overriding)
# 이번에는 메서드 오버라이딩으로 지상 유닛에게 이동 속도를 부여하는 
# 인스턴스 변수를 Unit 클래스에 추가해보고 이동 명령어까지 작성해보겠습니다.

# 이제 확인을 위해 지상 유닛을 생성해보도록 하겠습니다. 수정한 FlyableAttackUnit 클래스도 테스트해보겠습니다.

# 호버바이크 : 지상 유닛, 기동성 좋음
hoverbike = AttackUnit("호버바이크", 80, 20, 10) # 지상 이동 속도 10

# 우주 순양함 : 공중 유닛, 체력과 공격력이 좋음
space_ship = FlyableAttackUnit("우주 순양함", 500, 25, 3) # 비행 속도 3

hoverbike.move("11시")
space_ship.fly(space_ship.name, "9시")
space_ship.move("1시")