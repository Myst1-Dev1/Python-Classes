# Nossa base de dados fictícia (já está em ordem alfabética)
senhas_vazadas_db = [
    "123456", "admin123", "batman", "brasil2023", 
    "carlos", "flamengo", "gremio", "hunter2", 
    "naruto", "password", "qwerty", "senha123"
]

class MonitorVazamentos:
    def __init__(self, banco_de_dados):
        self.banco_de_dados = banco_de_dados
        
    def verificar_senha(self, senha_alvo):
        baixo = 0
        alto = len(self.banco_de_dados) - 1

        while baixo <= alto:
            meio = (baixo + alto) // 2
            
            # Pegamos a senha que está exatamente no meio da nossa lista
            chute = self.banco_de_dados[meio]

            if chute == senha_alvo:
                return True # Achamos! A senha vazou.
                
            elif chute > senha_alvo:
                # O nosso chute foi "alto" demais na ordem alfabética.
                # Então, o alvo só pode estar na metade de baixo da lista.
                alto = meio - 1
                
            else:
                # O nosso chute foi "baixo" demais na ordem alfabética.
                # Então, o alvo só pode estar na metade de cima da lista.
                baixo = meio + 1
                
        # Se o loop while terminar e não retornar True em nenhum momento,
        # significa que a senha não existe na lista.
        return False

# ==========================================
# TESTANDO SEU SISTEMA
# ==========================================
monitor = MonitorVazamentos(senhas_vazadas_db)

senha_cliente_1 = "hunter2"
senha_cliente_2 = "myst_seguro_99"

# Deve retornar True
print(f"A senha '{senha_cliente_1}' vazou? {monitor.verificar_senha(senha_cliente_1)}")

# Deve retornar False
print(f"A senha '{senha_cliente_2}' vazou? {monitor.verificar_senha(senha_cliente_2)}")