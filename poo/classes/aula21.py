# abstractmethod para qualquer método já decorado (@property e setter)
# É possível criar @property @property.setter @classmethod
# @staticmethod e métodos normais como abstratos, para isso
# use @abstractmethod como decorator mais interno.
# Foo - Bar são palavras usadas como placeholder
# para palavras que podem mudar na programação.
# from abc import ABC, abstractmethod


# class AbstractFoo(ABC):
#     def __init__(self, name):
#         self._name = None
#         self.name = name

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     @abstractmethod
#     def name(self, name): ...


# class Foo(AbstractFoo):
#     def __init__(self, name):
#         super().__init__(name)
#         # print('Sou inútil')

#     @AbstractFoo.name.setter
#     def name(self, name):
#         self._name = name


# foo = Foo('Bar')
# print(foo.name)

from abc import ABC, abstractmethod


class ContaBase(ABC):
    def __init__(self, usuario, senha):
        self.usuario = usuario
        self._senha = None
        # Essa atribuição dispara automaticamente o setter da classe filha!
        self.senha = senha

    # Getter concreto: todas as filhas herdam essa leitura pronta
    @property
    def senha(self):
        return f'{"*" * len(self._senha)} (tamanho: {len(self._senha)})'

    # Setter abstrato: cada filha é OBRIGADA a definir sua própria regra
    @senha.setter
    @abstractmethod
    def senha(self, valor): ...


class ContaComum(ContaBase):
    # Aponta para a property da classe mãe para sobrescrever só o setter
    @ContaBase.senha.setter
    def senha(self, valor):
        if len(valor) < 6:
            raise ValueError('Conta comum exige senha com no mínimo 6 caracteres.')
        self._senha = valor


class ContaAdmin(ContaBase):
    @ContaBase.senha.setter
    def senha(self, valor):
        tem_numero = any(char.isdigit() for char in valor)
        if len(valor) < 10 or not tem_numero:
            raise ValueError('Conta Admin exige no mínimo 10 caracteres e pelo menos 1 número.')
        self._senha = valor


# ==========================================
# TESTANDO AS REGRAS NA PRÁTICA
# ==========================================
user = ContaComum('myst', '123456')
print(f'{user.usuario} -> {user.senha}')  # Funciona!

admin = ContaAdmin('root', 'Senh@Forte99')
print(f'{admin.usuario} -> {admin.senha}')  # Funciona!

# Testando a validação falhar na criação do objeto:
try:
    admin_fraco = ContaAdmin('root_teste', '123456')
except ValueError as erro:
    print(f'[BLOQUEADO] {erro}')