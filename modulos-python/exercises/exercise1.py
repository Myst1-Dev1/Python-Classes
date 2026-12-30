from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from pytz import timezone

# 1. Data atual em São Paulo, conversão de fuso e Unix Timestamp
fuso_br = timezone('America/Sao_Paulo')
fuso_servidor = timezone('Asia/Tokyo')

agora_br = datetime.now(fuso_br)
agora_servidor = agora_br.astimezone(fuso_servidor)
timestamp_contrato = agora_br.timestamp()

# 2. Fim do período de teste (+7 dias com timedelta)
fim_trial = agora_br + timedelta(days=7)

# 3. Exibição formatada com strftime
fmt_completo = '%d/%m/%Y às %H:%M'
fmt_data = '%d/%m/%Y'

print('=== RESUMO DA ASSINATURA ===')
print(f'Contratado em (BR):      {agora_br.strftime(fmt_completo)}')
print(f'Horário servidor (JP):   {agora_servidor.strftime(fmt_completo)}')
print(f'Unix Timestamp:          {int(timestamp_contrato)}')
print(f'Fim do Trial (7 dias):   {fim_trial.strftime(fmt_completo)}\n')

# 4. Gerar 6 parcelas mensais com relativedelta
print('=== CRONOGRAMA DE COBRANÇAS ===')
for i in range(1, 7):
    data_parcela = agora_br + relativedelta(months=i)
    print(f'Parcela {i}: {data_parcela.strftime(fmt_data)}')
