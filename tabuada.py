N = int(input("Digite o número da tabuada: "))
M = int(input("Digite até onde deseja ver a tabuada: "))

for i in range(M + 1):
    print(f"{N} x {i} = {N * i}")
