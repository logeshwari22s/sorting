def quadratic_time(n):
    print("\n0(n^2)-quadratic time example")

    for i in range(n):
        for j in range(n):
            print(f"({i},{j})",end=" ")
        print()

n = int(input("enter value of n:"))

quadratic_time(n)