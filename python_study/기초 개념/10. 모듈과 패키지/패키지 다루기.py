# 파이썬에서의 패키지란 보통 여러 모듈들을 한 폴더 안에 담아 구성한다는 의미입니다.
# 프로그램의 규모가 커지면 모듈 하나만으로 관리하기 어렵고,
# 그러기에 관련 있는 기능끼리 모듈을 모으고 다시 모듈을 합쳐 패키지로 묶습니다.

# 패키지 만들기
# 현재 파일에 패키지 폴더를 만들어 보겠습니다. 주의점은 모듈과 같습니다.
# 패키지 폴더에서 3가지 파일을 만들었습니다. 3가지 파일중 __init__파일은 해당 폴더가 패키지라는 것을 명시하기 위해 만듭니다.
# 하지만 파이썬 3.3 버전부터는 이 파일이 없어도 상관없다만 호환성 문재를 위해 파일을 생성해 두는 것을 권장합니다.

# 패키지 사용하기
# 패키지를 사용하는 방법은 패키지명(travel) 뒤에 점을 찍고 모듈명을 적어 import 문으로 가져오면 됩니다.
# 그리고 해당 모듈의 클래스로 객체를 생성해 해당 클래스의 메서드를 호출해보겠습니다.

# example1

import travel.thailand # travel 패키지의 thailand 모듈 가져오기

trip_to = travel.thailand.ThailandPackage()
trip_to.detail()

# import 문만 사용할 때는 대상이 모듈이나 패키지여야 하고 클래스나 함수는 가져올 수 없습니다.
# 그러나 from ~ import 문을 사용하면 함수부터 클래스, 모듈, 패키지까지 모두 import할 수 있습니다.

# example2

# travel.thailand 모듈에서 ThailandPackage 클래스 가져오기
from travel.thailand import ThailandPackage

trip_to = ThailandPackage() # from ~ import 문에서는 travel.thailand. 제외
trip_to.detail()

# 이번에는 from ~ import 문으로 travel 패키지에서 vietnam 모듈을 가져오겠습니다.

# example3

from travel import vietnam

trip_to = vietnam.VietnamPackage() # travel. 생략
trip_to.detail()