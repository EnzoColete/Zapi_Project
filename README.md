# Envio de mensagens via Z-API com contatos do Supabase

Script em Python que lê contatos cadastrados em uma tabela do Supabase e envia,
via Z-API (WhatsApp), a mensagem personalizada:

```
Olá, <nome_contato> tudo bem com você?
```

São enviadas mensagens para até **3 contatos** (ou menos, se a tabela tiver
menos cadastros).

## Estrutura do projeto

```
.
├── main.py                     # ponto de entrada / orquestração do fluxo
├── config.py                   # leitura e validação das variáveis de ambiente
├── services/
│   ├── supabase_service.py     # busca dos contatos no Supabase
│   └── zapi_service.py         # envio de mensagens via Z-API
├── requirements.txt
├── .env
└── .gitignore
```

## 1. Pré-requisitos

- Python 3.10+
- Conta gratuita no [Supabase](https://supabase.com)
- Conta gratuita no [Z-API](https://www.z-api.io) com uma instância conectada
  ao WhatsApp (via QR Code)

## 2. Setup da tabela no Supabase

No **SQL Editor** do seu projeto Supabase, rode:

```sql
create table if not exists contacts (
  id serial primary key,
  nome text not null,
  telefone text not null,
  created_at timestamp with time zone default now()
);

insert into contacts (nome, telefone) values
  ('Maria', '5511999990001'),
  ('João', '5511999990002'),
  ('Ana', '5511999990003');
```

## 3. Configuração da Z-API

1. Crie uma conta gratuita em https://www.z-api.io
2. Crie uma instância e conecte seu WhatsApp escaneando o QR Code
3. No painel da instância, copie:
   - **Instance ID** → `ZAPI_INSTANCE_ID`
   - **Token** → `ZAPI_TOKEN`
4. Na aba **Segurança**, copie o **Client-Token** da conta → `ZAPI_CLIENT_TOKEN`
   (recomendado pela Z-API para autenticar as requisições)

## 4. Variáveis de ambiente

Copie o arquivo de exemplo e preencha com seus dados:

```bash
cp .env.example .env
```

```env
SUPABASE_URL=https://xxxxxxxxxxxx.supabase.co
SUPABASE_KEY=sua_anon_key_aqui
SUPABASE_TABLE=contacts

ZAPI_INSTANCE_ID=sua_instance_id
ZAPI_TOKEN=seu_token_da_instancia
ZAPI_CLIENT_TOKEN=seu_client_token

MAX_CONTACTS=3
```

## 5. Instalação

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## 6. Como rodar

```bash
python main.py
```

Saída esperada no console (e também salva em `envio.log`):

```
2026-06-16 10:00:00 [INFO] services.supabase_service: Encontrado(s) 3 contato(s) no Supabase.
2026-06-16 10:00:01 [INFO] __main__: Enviando para Maria (5511999990001): Olá, Maria tudo bem com você?
2026-06-16 10:00:01 [INFO] services.zapi_service: Mensagem enviada com sucesso para 5511999990001.
...
2026-06-16 10:00:03 [INFO] __main__: Execução finalizada. Sucesso: 3 | Falha: 0
```