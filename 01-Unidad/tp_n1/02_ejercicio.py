# ejercicio 2

num1 = [5, 7.2, 7, 10.45, "republica", "argentina"]

num2 = [2, 9.8, 3.1, 7, "argentina", 3]
operaciones = ["//", "*", "-", "+", "+", "*"]
result = []
justificacion = ["dividiendo numeros y quedandonos con la parte entera", "multiplicando numeros", "restando numeros", "sumando numeros", "concatenando string", "multiplicando un string por cinco"]

result.append(num1[0] // num2[0])
result.append(num1[1] * num2[1])
result.append(num1[2] - num2[2])
result.append(num1[3] + num2[3])
result.append(num1[4] + num2[4])
result.append(num1[5] * num2[5])

for i in range(len(num1)):
    print(f"{num1[i]} {operaciones[i]} {num2[i]} = {result[i]} [justificación: {justificacion[i]}]")

