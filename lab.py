"""Compare a última evidência disponível com o inventário do laboratório."""
import json
from datetime import datetime, timezone
from pathlib import Path
from painel import mostrar

AGORA = datetime(2026, 12, 20, 9, 20, tzinfo=timezone.utc)
INVENTARIO = ['PC-01', 'PC-02', 'PC-03']

def resumir(dados, agora, inventario, limite=600):
    linhas = []
    for pc in inventario:
        eventos = [e for e in dados if e['agent']['name'] == pc]
        if not eventos:
            linhas.append([pc, 0, '—', '—', 'Sem registro'])
            continue
        def hora(e):
            return datetime.fromisoformat(e['timestamp'].replace('Z', '+00:00'))
        ultimo = max(eventos, key=hora)
        idade = (agora - hora(ultimo)).total_seconds()
        estado = 'Rever relógio' if idade < 0 else 'Revisar janela' if idade > limite else 'Recente'
        linhas.append([pc, len(eventos), hora(ultimo).astimezone(timezone.utc).strftime('%H:%M:%S'),
                       ultimo['data']['win']['system']['eventID'], estado])
    return linhas

if __name__ == '__main__':
    dados = [json.loads(x) for x in Path('alertas.jsonl').read_text().splitlines() if x.strip()]
    linhas = resumir(dados, AGORA, INVENTARIO)
    mostrar(1, 'Os três computadores enviaram alertas?', 'SIEM  /  JSON',
            [('Inventário',len(linhas)),('Alertas na amostra',len(dados)),('Referência UTC','09:20')],
            ['Agente','Alertas','Último em UTC','Evento','Leitura'], linhas,
            'Sem alertas significa que o agente parou?',
            'Não. Verifique a conexão do agente, o canal de origem, o intervalo pesquisado e as regras que geram alertas.')
