"""
🛡️ Desafio: Sistema de Alertas de Segurança (Abstração + Mixin)
---------------------------------------------------------------
Objetivo: Unir Abstração, Herança e Mixins em um cenário real de backend/segurança,
plugando um sistema de notificações dentro de uma classe Firewall.

1. A Abstração (Notificador)
   - Criar a classe `Notificador`.
   - Criar o método `_enviar(self, msg)` disparando `NotImplementedError`.
   - Criar os métodos `alerta_critico(self, msg)` e `alerta_info(self, msg)`
     chamando `self._enviar(...)` com a formatação adequada.

2. Os Mixins (Especialistas)
   - `NotificadorConsoleMixin(Notificador)`: sobrescreve `_enviar` imprimindo
     a mensagem no console com o nome da classe (`self.__class__.__name__`).
   - `NotificadorArquivoMixin(Notificador)`: sobrescreve `_enviar` salvando
     a mensagem em `alertas.txt` (modo 'a', encoding='utf-8' e quebra de linha).

3. A União (Herança / Mixin)
   - Criar a classe `Firewall` herdando de um dos Mixins.
   - Receber `nome_rede` no `__init__`.
   - Criar `bloquear_ip(self, ip)`:
       * Se IP == '127.0.0.1' -> chama `self.alerta_info(...)`.
       * Qualquer outro IP    -> chama `self.alerta_critico(...)`.
"""

class Notificador:
    def _enviar(self, msg):
        raise NotImplementedError('Implemente um log aqui')

    def alerta_critico(self, msg):
        # 2. Chame self._enviar formatando a mensagem
        return self._enviar(f'🚨 [CRÍTICO]: {msg}')

    def alerta_info(self, msg):
        # 3. Chame self._enviar formatando a mensagem
        return self._enviar(f'ℹ️ [INFO]: {msg}')


class NotificadorConsoleMixin(Notificador):
    def _enviar(self, msg):
        print(f'{msg} ({self.__class__.__name__})')



class NotificadorArquivoMixin(Notificador):
    def _enviar(self, msg):
       msg_fomatada = f'{msg} ({self.__class__.__name__})'
       print('alert', msg_fomatada)

       with open('alertas.txt', 'w', encoding='utf-8') as arquivo:
           arquivo.write(msg_fomatada)
           arquivo.write('\n')
        


# 6. Plugue um dos Mixins aqui na herança!
class Firewall(NotificadorArquivoMixin):
    def __init__(self, nome_rede):
        self.nome_rede = nome_rede

    def bloquear_ip(self, ip):
        if ip == '127.0.0.1':
            return self.alerta_info(f'Tentativa de bloquear localhost ignorada na rede {self.nome_rede}')
        else:
            return self.alerta_critico(f'IP {ip} bloqueado na rede {self.nome_rede}')


# ==========================================
# TESTANDO SEU SISTEMA
# ==========================================
fw = Firewall('Rede-Producao')
fw.bloquear_ip('127.0.0.1')
fw.bloquear_ip('185.220.101.4')