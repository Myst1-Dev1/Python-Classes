# @staticmethod (metodos estaticos) sao inuteis em python
# Metodos estaticos sao metodos que estao dentro da classe
# mas nao tem acesso ao self e nem o cls
# em resumo sao funçoes que existem dentro da sua classe

'''
O professor Luiz Otávio levanta esse ponto de que métodos estáticos são "inúteis" porque, 
estruturalmente, eles poderiam ser apenas funções soltas criadas fora da classe.

Como o @staticmethod não recebe self (não enxerga o objeto) e não recebe cls (não enxerga a classe), 
ele é uma função completamente cega para o restante da sua estrutura Orientada a Objetos.

Então, por que usamos? Apenas para organização (Namespace).
Em Cibersegurança ou Ciência de Dados, você frequentemente precisará de "funções utilitárias" (helpers) 
que calculam ou validam algo isolado. Se o assunto dessa função tem relação direta com o objetivo da 
classe, nós a colocamos lá dentro para manter o código arrumado e fácil de encontrar.

Veja este exemplo de um validador de dados:
'''

import re

class TratamentoDeDados:
    def __init__(self, ip):
        self.ip = ip

    def processar_alvo(self):
        # Aqui é um método de instância, ele usa o self.ip
        if self.validar_formato_ip(self.ip):
            return f"Processando dados do IP {self.ip}"
        return "IP inválido."

    @staticmethod
    def validar_formato_ip(ip_texto):
        # Este método não usa self nem cls. 
        # Ele só recebe uma string, faz um teste matemático/lógico e devolve True ou False.
        # Poderia estar solto no arquivo, mas faz mais sentido morar dentro de 'TratamentoDeDados'.
        padrao = re.compile(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$")
        return bool(padrao.match(ip_texto))

# Chamando através do objeto:
tratador = TratamentoDeDados("192.168.0.1")
print(tratador.processar_alvo())

# Chamando direto pela classe (como se fosse uma biblioteca utilitária):
ip_valido = TratamentoDeDados.validar_formato_ip("999.abc.0.1")
print(f"O formato do IP é válido? {ip_valido}")

'''
Resumo de quando usar cada um:

Precisa ler ou alterar dados do objeto específico? Método de Instância (self).

Precisa criar um objeto de um jeito diferente ou ler dados globais da classe? Método de Classe 
(@classmethod / cls).

É só uma função de cálculo ou validação independente, mas que tem a ver com o assunto da classe? 
Método Estático (@staticmethod).
'''