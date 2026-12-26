import json
from lab import resumir, AGORA, INVENTARIO
with open('alertas.jsonl') as f:
    eventos = [json.loads(x) for x in f]
r = resumir(eventos[::-1],AGORA,INVENTARIO)
assert [x[-1] for x in r] == ['Recente','Revisar janela','Sem registro']
assert resumir(eventos,AGORA,INVENTARIO,900)[1][-1]=='Recente'
assert resumir([],AGORA,INVENTARIO)[0][1]==0
print("Testes concluídos sem divergências.")
