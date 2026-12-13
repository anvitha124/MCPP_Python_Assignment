print("n\....multiplication tables from 1 to 10.....")
for i in range(1,11):
    print(f"n\.....multiplication table of {i}")
    for j in range(1,11):
        mul=i*j
        print(f"{i}*{j}={mul}")
    print()    