# 주어진 코드를 활용해 부동산 프로그램을 작성하세요.
# 조건
# 1. 생성자로 인스턴스 변수를 정의한다. 매물 정보를 표시하는 show_detail() 메서드에서는 인스턴스 변수를 순서대로 출력한다.
# 2. 실행결과에 나온 3가지 매물을 객체로 만들고 총 매물 수를 출력한 뒤 show_detail() 메서드를 호출해 각 매물 정보를 표시한다.

# 총 3가지의 매물이 있습니다. 강남 아파트, 마포 오피스텔, 송파 빌라
# 각각 매매 10억 2010년, 전세 5억 2007년, 월세 500/50만 원 2000년 입니다.


class House:
    # 매물 초기화 : 위치, 건물 종류, 매물 종류, 가격, 준공 연도
    def __init__(self, location, house_type, deal_type, price, completion_year):
        self.lt = location
        self.ht = house_type
        self.dt = deal_type
        self.pri = price
        self.cy = completion_year

    # 매물 정보 표시
    def show_detail(self):
        print(f"{self.lt} {self.ht} {self.dt} {self.pri} 원 {self.cy}년")

class gm(House):
    def __init__(self):
        House.__init__(self, "강남", "아파트", "매매", "10억", 2010)

class mp(House):
    def __init__(self):
        House.__init__(self, "마포", "오피스텔", "전세", "5억", 2007)

class sp(House):
    def __init__(self):
        House.__init__(self, "송파", "빌라", "월세", "500/50만", 2000)

house1 = gm()
house2 = mp()
house3 = sp()

house_list = []
house_list.append(house1)
house_list.append(house2)
house_list.append(house3)

acount = len(house_list)

print(f"총 {acount}가지의 매물이 있습니다.")
for house in house_list:
    house.show_detail()