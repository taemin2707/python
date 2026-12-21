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

# 앞에 건물 유닛 클래스를 만들 때 pass로만 남겨 둔 __init__() 생성자의 코드를 완성해보겠습니다.
# Unit 클래스를 상속받으므로 Unit 클래스의 __init__() 생성자를 활용하면 됩니다.
# 여기서 클래스에서 이름을 적지 않고도 부모 클래스에 접근하는 방법이 있습니다.
# 바로 super()함수를 사용하는것 입니다. super()함수는 상속하는 부모 클래스의 메서드를 사용할 떄 필요합니다.
# super()함수를 사용하는 문장에서는 self를 함꼐 사용하지 않으니 이 점을 주의해야 합니다.

# example1

class BuildingUnit(Unit):
    def __init__(self, name, hp, location):
        # Unit.__init__(self, name, hp, 0) # 지상 이동 속도 0, 건물 지상 이동 불가
        super().__init__(name, hp, 0) # 부모 클래스 접근, self 없이 사용
        self.location = location

# 보급고 : 건물 유닛, 1개 건물 유닛 = 8유닛
supply_depot = BuildingUnit("보급고", 500, "7시") # 체력 500, 생성 위치 7시

# 다중 상속 시 super()함수를 사용하면 순서상 가장 먼저 상속받은 클래스에 접근하게됩니다.
# 그러므로 다중 상속을 할 때 모든 부모 클래스의 생성자를 호출하려면 super()함수를 사용하지 않고
# 각 부모 클래스의 이름을 명시해서 접근해야합니다.

# example2

class Test1:
    def __init__(self):
        print("Test1 생성자")

class Test2:
    def __init__(self):
        print("Test2 생성자")

class Result1(Test1, Test2):
    def __init__(self):
        super().__init__()

T_Result1 = Result1() # Test1

class Result2(Test2, Test1): # 상속 순서 변경
    def __init__(self):
        super().__init__()

T_Result2 = Result2() # Test2

class All_Result(Test1, Test2):
    def __init__(self):
        Test1.__init__(self) # Test1 클래스 생성자 호출
        Test2.__init__(self) # Test2 클래스 생성자 호출

A_Result = All_Result() # Test1, Test2