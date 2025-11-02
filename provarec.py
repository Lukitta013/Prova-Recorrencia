#Porva Recorrência Arakakai, Lucas Inácio de Carvalho 2°DSM

h = int(input('numero: '))
z = int(input('Numero: '))
soma = 0
a = z
b = 2
for i in range(1, h + 1):
    termo = a / b
    soma += termo
    print(f"{a:.2f}/{b:.2f}")
    a = a * (-2)
    b = b * (i + 2)

print(f"Soma final: {soma:.4f}")
