# SIEM em casa • Os logs estão chegando?

Antes de procurar uma ameaça, quero saber de quais computadores recebi informação. Coloquei três PCs no inventário do exercício e comparei os nomes com os alertas de uma janela de 20 minutos.

**Escopo:** a imagem é do meu leitor em Python com quatro alertas sintéticos em formato simplificado. A instalação do Wazuh e a coleta nas máquinas pessoais são a etapa prática a fazer. O programa não se conecta ao Wazuh.

![Resultado do laboratório 1 em Python](resultado.png)

## Como praticar

Baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra um terminal dentro dela. Use Python 3.10 ou mais recente. No Windows, se necessário, troque `python` por `py`. No Linux ou macOS, use `python3`.

```bash
python lab.py
python testes.py
```

O primeiro comando de execução imprime a análise e atualiza [resultado.html](resultado.html). Abra o arquivo salvo no navegador, filtre a tabela e clique na pergunta para conferir a explicação. O segundo verifica a amostra original. Para começar sem instalar nada, abra diretamente o HTML baixado.

## De onde viria o dado?

Um SIEM reúne eventos de segurança para pesquisa e correlação. No Wazuh, o agente acompanha fontes no computador, o servidor decodifica eventos e aplica regras, o indexador permite pesquisar os dados indexados e o dashboard apresenta os resultados.

## Como li a amostra

1. Abra [alertas.jsonl](alertas.jsonl) em um editor. Cada linha representa um alerta. Localize `agent.name`, `timestamp` e `data.win.system.eventID`.
2. Em [lab.py](lab.py), confira o inventário. Ele inclui o PC-03, mesmo sem linha para ele. Se eu começasse pelos dados recebidos, esse computador sumiria da análise.
3. O relógio do exemplo está fixo em 09h20 UTC. Para cada máquina, escolho o registro com maior horário. Acima de dez minutos sem alerta, peço revisão. Esse limite serve para a prática, não é uma regra de disponibilidade.
4. O último alerta do PC-01 tem 3min59s. O do PC-02 tem 14min48s. O PC-03 não aparece na amostra. São três situações distintas.

## Como validar no meu próprio Windows

1. Em uma rede privada de laboratório, siga o [Quickstart oficial](https://documentation.wazuh.com/current/quickstart.html) para os componentes centrais em Linux. Confira recursos e sistemas suportados antes. Guarde as credenciais fora do projeto.
2. No painel, localize a opção de adicionar agente. Escolha Windows e arquitetura correspondentes, endereço privado do servidor e um nome exclusivo. Execute as instruções geradas somente no seu computador e inicie o agente. Confirme o estado ativo no painel.
3. No Windows, abra `eventvwr.msc` e consulte **Logs do Windows → Segurança**. Escolha um evento benigno de uso normal e anote computador, ID e horário com fuso. Confira na configuração do agente se o canal e o tipo de evento escolhido fazem parte da coleta.
4. No dashboard, selecione o intervalo correspondente, filtre pelo agente e procure o ID do evento em `data.win.system.eventID`. Compare o horário da origem com o do resultado. O canal pode ter filtros e nem todo evento coletado gera um alerta.
5. Se não encontrar, confira conexão, relógios, canal, regras e intervalo. Verifique também se há outro alerta recente do mesmo agente. Registre “sem correspondência” se não conseguir confirmar. Repita para o segundo PC com outro nome.
6. Guarde as evidências públicas apenas depois de ocultar nomes, IPs reais, identificadores e credenciais. Nunca envie os logs pessoais para este repositório.

| Máquina de treino | Evidência local | Evidência no painel | Conclusão |
|---|---|---|---|
| Primeiro PC real | A registrar | A registrar | Coleta pendente |
| Segundo PC real | A registrar | A registrar | Coleta pendente |

O arquivo de exemplo usa somente alguns campos. Para trabalhar com dados reais, crie uma cópia privada com os mesmos campos, remova identificadores e ajuste o inventário e a referência de tempo. Nunca publique o HTML resultante com dados reais.

## Agora mude uma coisa

Em uma cópia de `lab.py`, altere o limite de 600 para 900 segundos. O PC-02 passa a recente. O PC-03 continua sem registro. Mudou a classificação, embora os dados sejam idênticos.

## O que aprendi com o exemplo

Um alerta recente é uma evidência pontual. Para dizer que a coleta está saudável, eu também preciso verificar a conexão do agente e acompanhar uma fonte com comportamento conhecido.

**Pergunta de entrevista:** por que não marcar o PC-03 como desligado? Ele pode estar ligado e não ter gerado nenhum alerta no recorte. Faltam informações sobre o agente e a origem.

### Para conferir

[Wazuh • Coleta de logs do Windows](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/configuring-log-collection/configuration.html) · [Registro de agentes](https://documentation.wazuh.com/current/user-manual/agent/agent-enrollment/index.html)

[Voltar ao portfólio de Bruno Nunes](https://github.com/bruno-dsn)

