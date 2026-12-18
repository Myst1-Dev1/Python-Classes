# Classes decoradoras (Decorator classes)
class Multiplicar:
    def __init__(self, multiplicador):
        self._multiplicador = multiplicador

    def __call__(self, func):
        def interna(*args, **kwargs):
            resultado = func(*args, **kwargs)
            return resultado * self._multiplicador
        return interna


@Multiplicar(2)
def soma(x, y):
    return x + y


dois_mais_quatro = soma(2, 4)
print(dois_mais_quatro)

# Dica: a grande vantagem de usar uma classe em vez de uma função decoradora comum é quando 
# você precisa guardar estado ou várias configurações dentro do self, como contar quantas vezes a 
# função foi chamada).