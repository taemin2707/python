class TestModule1:
    def p_test1(self):
        print("테스트 1번 입니다.")

# 모듈 직접 실행하기

if __name__ == "__main__": # 모듈 직접 실행
    print("test1 모듈 직접 실행")
    print("이 문장은 모듈을 직접 실행할 때만 출력됩니다.")
    test_pg = TestModule1()
    test_pg.p_test1()
else: # 외부에서 모듈 호출
    print("외부에서 test1 모듈 호출")