# # membro = Classe(valor), Classe['chave']
# # chave = Classe.chave.name
# # valor = Classe.chave.value
# import enum

# def mover(direcao):
#     print(f'Movendo para {direcao}')
# # Direcoes = enum.Enum('Direcoes', ['ESQUERDA', 'DIREITA'])


# mover('esquerda')
# mover('direita')
# mover('acima')
# mover('abaixo')
# class Direcoes(enum.Enum):
#     ESQUERDA = enum.auto()
#     DIREITA = enum.auto()
#     ACIMA = enum.auto()
#     ABAIXO = enum.auto()


# print(Direcoes(1), Direcoes['ESQUERDA'], Direcoes.ESQUERDA)
# print(Direcoes(1).name, Direcoes.ESQUERDA.value)


# def mover(direcao: Direcoes):
#     if not isinstance(direcao, Direcoes):
#         raise ValueError('Direção não encontrada')

#     print(f'Movendo para {direcao.name} ({direcao.value})')


# mover(Direcoes.ESQUERDA)
# mover(Direcoes.DIREITA)
# mover(Direcoes.ACIMA)
# mover(Direcoes.ABAIXO)




# Um exemplo bem comum no dia a dia de backend e APIs (onde o Enum brilha muito) é controlar 
# status fixos, como o estado de um pedido ou de uma tarefa em fila:
import enum


class StatusPedido(enum.Enum):
    PENDENTE = 'pendente'
    PROCESSANDO = 'processando'
    ENVIADO = 'enviado'
    CANCELADO = 'cancelado'


def atualizar_status(id_pedido: int, novo_status: StatusPedido) -> None:
    if not isinstance(novo_status, StatusPedido):
        raise ValueError(f'Status inválido: {novo_status}')

    print(f'Pedido #{id_pedido} atualizado para: {novo_status.name} (valor: "{novo_status.value}")')

    if novo_status == StatusPedido.CANCELADO:
        print('-> Disparando estorno automático...')


# ==========================================
# TESTANDO
# ==========================================
atualizar_status(101, StatusPedido.PROCESSANDO)
atualizar_status(101, StatusPedido.CANCELADO)

# Se tentar passar uma string solta (mesmo escrita certa), ele bloqueia:
try:
    atualizar_status(101, 'enviado')  # type: ignore
except ValueError as erro:
    print(f'[ERRO] {erro}')

# Por que usar Enum em vez de strings soltas?
# Zero erro de digitação: Se você usar strings soltas ('enviado', 'Enviado', 'enviadu'), um erro de 
# uma letra gera um bug silencioso. Com Enum, o editor completa o nome (StatusPedido.ENVIADO) e o 
# Python avisa se você errar.
# Valores reais em vez de auto(): No exemplo do curso, o enum.auto() gera números (1, 2, 3...). Em 
# APIs e bancos de dados, é muito mais comum atribuir strings ('pendente', 'enviado') para que o 
# .value já saia legível no JSON ou no banco.
# Integração direta com FastAPI: Quando você for para o FastAPI, usar class StatusPedido(str, enum.Enum)
#  faz a API validar automaticamente se o cliente enviou um dos valores permitidos — se mandarem 
# qualquer outra coisa na requisição, o próprio FastAPI já devolve erro 422 sem você precisar escrever 
# um if.