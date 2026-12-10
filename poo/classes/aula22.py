# Polimorfismo em Python Orientado a Objetos
# Polimorfismo é o princípio que permite que
# classes deridavas de uma mesma superclasse
# tenham métodos iguais (com mesma assinatura)
# mas comportamentos diferentes.
# Assinatura do método = Mesmo nome e quantidade
# de parâmetros (retorno não faz parte da assinatura)
# Opinião + princípios que contam:
# Assinatura do método: nome, parâmetros e retorno iguais
# SO"L"ID
# Princípio da substituição de liskov
# Objetos de uma superclasse devem ser substituíveis
# por objetos de uma subclasse sem quebrar a aplicação.

from abc import ABC, abstractmethod

'''
O que é o ABC na prática?
ABC significa Abstract Base Class (Classe Base Abstrata). Ele é uma classe pronta do próprio Python 
(do módulo abc) que funciona como um "ativador de regras".

Quando você faz class Notificacao(ABC):, você está ligando o modo fiscalização naquela classe. 
Sem herdar de ABC, o decorator @abstractmethod não faz absolutamente nada — o Python simplesmente ignora ele.

Com o ABC ligado, a sua classe Notificacao ganha duas travas automáticas:

Proíbe criar objetos da classe mãe: Você não consegue fazer n = Notificacao('oi'). Isso faz todo 
sentido, porque uma "Notificação genérica" não sabe como se enviar (é por e-mail? SMS? WhatsApp?). 
Ela só existe para ser um molde.

Obriga as filhas a cumprirem o contrato: Se você criar uma class NotificacaoWhatsApp(Notificacao): 
e esquecer de criar o método enviar dentro dela, o Python bloqueia na hora que você tentar instanciar, 
avisando com um TypeError que faltou implementar o método obrigatório.
'''

# Superclasse (Contrato)
# class Notificacao(ABC):
#     def __init__(self, mensagem: str) -> None:
#         self.mensagem = mensagem

#     # Assinatura: nome 'enviar', apenas 'self' de parâmetro, retorno -> bool
#     @abstractmethod
#     def enviar(self) -> bool: ...


# # Subclasse 1: Mesmo método, comportamento 1
# class NotificacaoEmail(Notificacao):
#     def enviar(self) -> bool:
#         print(f'[E-MAIL] Enviando alerta: {self.mensagem}')
#         return True  # Respeita o retorno bool do contrato


# # Subclasse 2: Mesmo método, comportamento 2
# class NotificacaoSMS(Notificacao):
#     def enviar(self) -> bool:
#         print(f'[SMS] Enviando alerta urgente: {self.mensagem}')
#         return False  # Simulando falha no envio, mas ainda retorna bool


# # =========================================================
# # AQUI ENTRA O POLIMORFISMO + SUBSTITUIÇÃO DE LISKOV
# # =========================================================
# # Esta função espera a SUPERCLASSE (Notificacao).
# # Ela não precisa saber SE é E-mail ou SMS — só precisa saber que
# # o objeto tem o método .enviar() que devolve True ou False.
# def notificar(notificacao: Notificacao) -> None:
#     notificacao_enviada = notificacao.enviar()

#     if notificacao_enviada:
#         print('Status: Notificação enviada com sucesso!\n')
#     else:
#         print('Status: Falha ao enviar notificação.\n')


# # Testando a substituição:
# alerta_email = NotificacaoEmail('Tentativa de invasão bloqueada.')
# alerta_sms = NotificacaoSMS('Servidor principal caiu!')

# # Passamos subclasses no lugar da superclasse sem quebrar nada
# notificar(alerta_email)
# notificar(alerta_sms)

class Pet(ABC):
    def __init__(self, name: str, weight: float, age: int) -> None:
        self.name = name
        self.weight = weight
        self.age = age

    @abstractmethod
    def setPetName(self, name: str) -> str: ...

    @abstractmethod
    def setPetWeight(self, weight: float) -> float: ...

    @abstractmethod
    def setPetAge(self, age: int) -> int: ...
    

class CreatePet(Pet):
    def setPetName(self, name: str) -> str:
        self.name = name
        return 'Thor'

    def setPetWeight(self, weight: float) -> float:
        self.weight = weight
        return weight

    def setPetAge(self, age: int) -> int:
        self.age = age
        return age


def adopt_a_pet(pet: Pet):
    name = pet.setPetName('Thor')
    weight = pet.setPetWeight(pet.weight)
    age = pet.setPetAge(pet.age)

    return print(f'O nome do seu pet é {name} com altura {weight} e idade {age}')

garfield = CreatePet('Garfield', 22.0, 2)
print(f'Antes da adoção: {garfield.name}')

adopt_a_pet(garfield)
print(f'Depois da adoção: {garfield.name}')


# ABC = define a regra (o contrato).
# Polimorfismo = mesmo método, comportamentos diferentes.
# Liskov = respeitar os parâmetros e retornos do contrato para não quebrar quem usa a classe mãe.