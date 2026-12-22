# Piloto de gestão de mudanças

O cenário inicial é um ajuste de HPA em PRD. A regra do piloto exige CAT e CAB, nessa ordem, com duas pessoas diferentes da pessoa solicitante. A janela dura uma hora a partir do início informado. A execução é manual e o responsável registra o resultado e a evidência em texto ou link.

## Testar no computador

1. Clone este repositório e execute `python3 local.py` na pasta do projeto.
2. Abra http://127.0.0.1:8000. Em **Nova GMUD**, clique em **Preencher exemplo de HPA** e envie.
3. Troque para o perfil **CAT** e devolva com uma justificativa. Volte a **Solicitante**, edite e reenvie. Aprove no **CAT** e depois no **CAB**.
4. Volte ao perfil **Solicitante**, inicie a execução dentro da janela e conclua com uma evidência. Expanda o histórico para conferir as decisões.

O modo local usa identidades fictícias, parecer simulado e dados em memória. Reiniciar o servidor limpa as GMUDs locais.

## Configurar na AWS

O pacote inclui um template AWS SAM para API Gateway HTTP API, Lambda e DynamoDB. A tabela registra a versão e o histórico da GMUD. O DynamoDB Streams dispara a triagem em segundo plano. A aplicação invoca um **Bedrock Agent** existente e registra o parecer ou encaminha para triagem manual quando a chamada falha. Para reduzir o escopo do piloto, o backend usa o estado da GMUD no DynamoDB, e a execução e a coleta de evidências são manuais.

Pré-requisitos na mesma região da stack:

- **Amazon Cognito** com domínio de login e cliente público que aceite Authorization Code com PKCE e escopo `openid`. Configure a federação com o Entra ID se desejar usar SSO. Atribua a contas de teste os grupos Cognito `CAT` e `CAB`. Use uma terceira conta para solicitar.
- **Amazon Bedrock Agent** com alias preparado e permissão de leitura para as fontes que você vincular. Se o agente tiver uma Knowledge Base, use somente políticas e runbooks aprovados para o piloto. Configure instruções para sugerir risco, verificar completude e citar referências quando disponíveis. O agente deve ter apenas ferramentas de leitura.
- **AWS SAM CLI** e credenciais autorizadas para uma conta de testes.

Execute:

```sh
sam validate
sam build
sam deploy --guided
```

Forneça o ID do user pool, o ID do cliente Cognito, o domínio HTTPS de login sem barra final, o ID do agente e o ID do alias. Após a stack subir, adicione exatamente a URL `PortalUrl` às URLs de callback permitidas no cliente Cognito e acesse o portal.

O backend valida os grupos e a versão antes de cada decisão. A tabela é preservada quando a stack é excluída. Para usar fora do piloto, valide as regras reais do CAT e CAB e teste autenticação, triagem e permissões na conta de destino.
