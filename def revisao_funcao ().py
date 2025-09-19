def calcula_imc(kg,m):
    imc = (kg) / (m * m)
    return imc

peso = float(input("qual o seu peso?"))
altura = float(input("qual a sua altura em metros?"))

print ("peso:", peso)
print ("altura:", altura)

print("seu imc é:", calcula_imc(kg = peso, m = altura))