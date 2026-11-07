# Metodos de classe
# São metodos onde "self" será "cls", ou seja,
# ao invez de receber a instancia no primeiro parametro
# recebemos a propria classe

class UsuarioSistema:
    def __init__(self, nome, nivel_acesso):
        self.nome = nome
        self.nivel_acesso = nivel_acesso

    # Método de classe: recebe 'cls' (a própria classe UsuarioSistema)
    @classmethod
    def criar_admin(cls, nome):
        # É a mesma coisa que fazer: UsuarioSistema(nome, 5)
        # Retornamos uma instância pronta e configurada
        return cls(nome, nivel_acesso=5)

    @classmethod
    def criar_convidado(cls, nome):
        return cls(nome, nivel_acesso=1)

# 1. Criação normal (usando o __init__)
user_comum = UsuarioSistema('Myst', 3)

# 2. Criação usando os Métodos de Classe
# Note que chamamos a função DIRETO na classe, sem instanciar antes!
admin = UsuarioSistema.criar_admin('Root')
convidado = UsuarioSistema.criar_convidado('Anonimo')

print(f"{admin.nome} tem acesso nível {admin.nivel_acesso}")
print(f"{convidado.nome} tem acesso nível {convidado.nivel_acesso}")