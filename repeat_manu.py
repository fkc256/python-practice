while True:
    print("\n=== 메뉴 ===")
    print("1) 인사하기")
    print("2) 두 수 더하기")
    print("0) 종료")

    choice = input("선택: ")
    
    if choice == "1":
        name = input("이름: ")
        print(f"{name}님 안녕하세요!")

    elif choice == "2":
        a = int(input("a: "))
        b = int(input("b: "))
        print("결과", a + b)

    elif choice == "0":
        print("프로그램을 종료합니다.")
        break

    else:
        print("잘못된 입력입니다. 0~2 중에서 선택하세요.")


    

  