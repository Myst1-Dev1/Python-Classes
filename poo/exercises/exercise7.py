# ==============================================================================
# REVISÃO COMPLETA DE POO EM PYTHON (COM TEMA DE RPG)
# ==============================================================================
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum


# ==============================================================================
# 1. ENUM (Conjunto fixo de valores)
# - Substitui strings/números soltos por opções fechadas e seguras.
# - Evita erros de digitação e ativa autocomplete no editor.
# - Acesso: Gender.MASCULINO.name ('MASCULINO') | .value ('Masculino')
# ==============================================================================
class Gender(Enum):
    MASCULINO = 'Masculino'
    FEMININO = 'Feminino'
    OUTRO = 'Outro'


# ==============================================================================
# 2. @dataclass (Classes de dados sem boilerplate)
# - Gera automaticamente __init__, __repr__ e __eq__.
# - frozen=True: torna o objeto imutável após criado.
# - field(default_factory=list): cria uma lista nova por instância.
# - __post_init__: roda logo após o __init__ gerado (ótimo para validações).
# ==============================================================================
@dataclass
class Arma:
    nome: str
    dano_base: int
    efeitos: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.dano_base < 0:
            raise ValueError('Dano base não pode ser negativo.')


@dataclass
class Inventario:
    itens: list[str] = field(default_factory=list)

    def adicionar(self, item: str) -> None:
        self.itens.append(item)


# ==============================================================================
# 3. CLASSES DECORADORAS (__init__ + __call__)
# - Útil quando o decorator precisa guardar estado ou configuração no self.
# - __init__: recebe os parâmetros do @Decorador(parametro).
# - __call__: recebe a função decorada e retorna a função interna (wrapper).
# ==============================================================================
class ExigirVivo:
    def __init__(self, acao: str) -> None:
        self.acao = acao

    def __call__(self, func):
        def interna(personagem, *args, **kwargs):
            if not personagem.esta_vivo:
                print(f'💀 {personagem.nome} está nocauteado e não pode {self.acao}!')
                return 0
            return func(personagem, *args, **kwargs)
        return interna


# ==============================================================================
# 4. CLASSES ABSTRATAS (ABC), ENCAPSULAMENTO (@property) E RELAÇÕES
# - ABC: contrato com fiscalização automática.
#   1) Não pode ser instanciada diretamente: Character() -> TypeError.
#   2) Obriga subclasses a implementarem todos os @abstractmethod.
# - Encapsulamento: use _atributo + @property/@setter quando precisar validar,
#   proteger (somente leitura) ou calcular valores na hora.
# - Agregação (independente): personagem equipa uma Arma criada fora dele.
# - Composição (dependente): personagem cria seu próprio Inventario no __init__.
# ==============================================================================
class Character(ABC):
    def __init__(self, nome: str, gender: Gender, hp_max: int) -> None:
        self.nome = nome
        self.gender = gender
        self.hp_max = hp_max
        self._hp = hp_max                  # Atributo interno (encapsulado)
        self.arma: Arma | None = None      # Agregação: pode existir fora
        self.inventario = Inventario()     # Composição: nasce e morre com o objeto

    # Getter: leitura controlada do HP
    @property
    def hp(self) -> int:
        return self._hp

    # Setter: validação automática (trava HP entre 0 e hp_max)
    @hp.setter
    def hp(self, valor: int) -> None:
        self._hp = max(0, min(valor, self.hp_max))

    # Property somente leitura (sem @setter) e calculada na hora
    @property
    def esta_vivo(self) -> bool:
        return self._hp > 0

    # Contrato obrigatório para todas as subclasses
    @abstractmethod
    def atacar(self, alvo: 'Character') -> int: ...


# ==============================================================================
# 5. POLIMORFISMO + SUBSTITUIÇÃO DE LISKOV (LSP)
# - Polimorfismo: subclasses com o MESMO método (mesma assinatura),
#   mas comportamentos diferentes.
# - Liskov (o "L" do SOLID): qualquer subclasse (Mago, Guerreiro) pode
#   substituir a superclasse (Character) sem quebrar quem chama o método.
# - Regra de ouro: manter mesma quantidade de parâmetros e mesmo tipo de retorno.
# ==============================================================================
class Mago(Character):
    def __init__(self, nome: str, gender: Gender) -> None:
        super().__init__(nome, gender, hp_max=80)
        self.mana = 100

    @ExigirVivo('lançar magia')
    def atacar(self, alvo: Character) -> int:
        dano = 20 + (self.arma.dano_base if self.arma else 0)
        alvo.hp -= dano  # Dispara o @hp.setter automaticamente
        print(f'🔥 {self.nome} lançou Bola de Fogo em {alvo.nome}!')
        return dano


class Guerreiro(Character):
    def __init__(self, nome: str, gender: Gender) -> None:
        super().__init__(nome, gender, hp_max=120)

    @ExigirVivo('atacar com espada')
    def atacar(self, alvo: Character) -> int:
        dano = 15 + (self.arma.dano_base if self.arma else 0)
        alvo.hp -= dano
        print(f'⚔️ {self.nome} golpeou {alvo.nome}!')
        return dano


# Função polimórfica: não precisa de if/else para saber se é Mago ou Guerreiro
def executar_turno(atacante: Character, defensor: Character) -> None:
    dano = atacante.atacar(defensor)
    print(f'   Dano: {dano} | HP restante de {defensor.nome}: {defensor.hp}/{defensor.hp_max}\n')


# ==============================================================================
# 6. @abstractmethod COM @property / @setter (Regra do decorator mais interno)
# - @abstractmethod fica sempre colado no def (mais interno).
# - Na classe filha, aponte para a property da mãe: @ClasseMae.prop.setter
# ==============================================================================
class ContaBase(ABC):
    def __init__(self, senha: str) -> None:
        self._senha = ''
        self.senha = senha  # Dispara o setter da classe filha

    @property
    def senha(self) -> str:
        return '*' * len(self._senha)

    @senha.setter
    @abstractmethod
    def senha(self, valor: str) -> None: ...


class ContaAdmin(ContaBase):
    @ContaBase.senha.setter
    def senha(self, valor: str) -> None:
        if len(valor) < 10:
            raise ValueError('Admin precisa de pelo menos 10 caracteres.')
        self._senha = valor


# ==============================================================================
# 7. METACLASSES (type, __new__, __call__)
# - Se uma classe cria objetos, a metaclasse é a fábrica que cria classes.
# - Meta.__new__: roda na DEFINIÇÃO da classe (injeta/valida métodos).
# - Meta.__call__: roda na INSTANCIAÇÃO da classe (chama __new__ e __init__).
# - Na prática: raro escrever do zero, mas é a base do ABC, Django ORM e Pydantic.
# ==============================================================================
class MetaExemplo(type):
    def __new__(mcs, name, bases, dct):
        cls = super().__new__(mcs, name, bases, dct)
        cls.criado_por = 'MetaExemplo'
        return cls


class Boss(metaclass=MetaExemplo):
    pass


# ==============================================================================
# TESTANDO TUDO NA PRÁTICA
# ==============================================================================
if __name__ == '__main__':
    cajado = Arma(nome='Cajado Arcano', dano_base=10, efeitos=['Fogo'])
    espada = Arma(nome='Espada Longa', dano_base=12)

    mago = Mago('Gandalf', Gender.MASCULINO)
    guerreiro = Guerreiro('Arthur', Gender.MASCULINO)

    # Agregação: equipando armas criadas fora dos personagens
    mago.arma = cajado
    guerreiro.arma = espada

    # Composição: usando o inventário interno
    mago.inventario.adicionar('Poção de Mana')

    executar_turno(mago, guerreiro)
    executar_turno(guerreiro, mago)

    print(f'Dataclass repr: {cajado}')
    print(f'Metaclass attr: {Boss.criado_por}')
