# Convenção Python: Nomes de classes começam com Letra Maiúscula (PascalCase)
class Cpu:
    def __init__(self, marca, nucleos):
        self.marca = marca
        self.nucleos = nucleos

    # Todo método de classe PRECISA receber o self, mesmo que não o use diretamente.
    def processar(self):
        return 'Processando dados...'


class Servidor:
    # Em vez de receber um objeto 'cpu' pronto, recebemos os DADOS para criar a cpu.
    def __init__(self, ip, marca_cpu, nucleos_cpu):
        
        # 1. ENCAPSULAMENTO:
        # Colocamos dois underlines (__) antes do nome do atributo.
        # Isso avisa ao Python: "Este atributo é PRIVADO. Ninguém fora desta classe pode alterá-lo".
        self.__ip = ip
        
        # 2. COMPOSIÇÃO:
        # O Servidor está INSTANCIANDO a Cpu aqui dentro. 
        # Ou seja, o Servidor é o "Dono" absoluto desta CPU. 
        # Se você rodar 'del servidor1', essa cpu será destruída junto com ele.
        self.cpu = Cpu(marca_cpu, nucleos_cpu)

    # 3. GETTER (Property) para o Encapsulamento:
    # Já que o IP é privado e ninguém pode tocá-lo, como fazemos para apenas LER o IP?
    # Usamos o decorador @property. Ele transforma esse método para ser acessado como se fosse um atributo.
    @property
    def ip(self):
        return self.__ip

    def detalhes(self):
        # Aqui usamos self.ip (acessando a property que criamos acima)
        # e acessamos os dados da nossa classe Composta (self.cpu.marca)
        print(f"Servidor IP: {self.ip} | CPU: {self.cpu.marca} ({self.cpu.nucleos} núcleos)")


# ==========================================
# TESTANDO COMO ESSA BASE FUNCIONA
# ==========================================

# Veja que eu passo os dados da CPU direto na criação do Servidor
meu_servidor = Servidor('192.168.0.10', 'Intel', 16)

# Testando o GETTER do encapsulamento (Acessa como variável, sem os parênteses)
print(f"Lendo o IP de fora: {meu_servidor.ip}")

# Testando a visualização geral
meu_servidor.detalhes()

# Se você tentasse forçar a alteração do IP assim: meu_servidor.__ip = '0.0.0.0'
# O Python não iria alterar o IP verdadeiro usado pela classe. Ele está protegido!

class DataCenter:
    def __init__(self, nome):
        self.nome = nome
        # AGREGAÇÃO: Começamos com uma lista vazia. 
        # Os objetos 'Servidor' serão injetados aqui depois.
        self.servidores = []

    def adicionar_servidor(self, servidor):
        self.servidores.append(servidor)
        print(f"[+] Novo servidor alocado no DataCenter {self.nome}.")

    def listar_servidores(self):
        print(f"\n--- Infraestrutura: {self.nome} ---")
        if not self.servidores:
            print("Nenhum servidor online neste momento.")
            return

        # Percorremos a lista de objetos e chamamos o método de cada um
        for maquina in self.servidores:
            maquina.detalhes()


# ==========================================
# TESTANDO A AGREGAÇÃO NA PRÁTICA
# ==========================================

# 1. Os servidores são criados de forma INDEPENDENTE (Eles existem por si só)
servidor_sp = Servidor('189.0.0.1', 'AMD EPYC', 32)
servidor_rj = Servidor('189.0.0.2', 'Intel Xeon', 64)

# 2. Criamos o DataCenter (O "Todo")
datacenter_brasil = DataCenter('TechCorp Latam')

# 3. Fazemos a AGREGAÇÃO (Injetamos as "Partes" dentro do "Todo")
datacenter_brasil.adicionar_servidor(servidor_sp)
datacenter_brasil.adicionar_servidor(servidor_rj)

# 4. O DataCenter agora consegue comandar os servidores que estão dentro dele
datacenter_brasil.listar_servidores()