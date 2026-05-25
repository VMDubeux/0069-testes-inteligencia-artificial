# média aritmética simples
def calcular_media(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)

if __name__ == "__main__":
    notas = [7, 8, 9, 10]
    resultado = calcular_media(notas)
    print(f"Média: {resultado}")

