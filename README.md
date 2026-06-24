# Whatsapp-automation 

Este projeto é uma solução em Python que integra o **Supabase** (Banco de Dados) e a **Z-API** (Mensageria) para buscar contatos cadastrados e enviar mensagens personalizadas no WhatsApp.

## Tecnologias Utilizadas
* Python 3.12
* Supabase (PostgreSQL)
* Z-API
* `python-dotenv`, `requests`, `supabase`

## ⚙️ Setup do Banco de Dados (Supabase)
No Supa base, você deve criar uma tabela chamada `contacts` no SQL Editor com a seguinte estrutura:

```sql
CREATE TABLE contacts (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL
);

## Variáveis de Ambiente
Para o projeto rodar localmente, você precisará criar um arquivo `.env` na raiz do projeto. 

Crie o arquivo e adicione as suas credenciais conforme o modelo abaixo:

```env
SUPABASE_URL=url-projeto
SUPABASE_KEY=anon_public_key
ZAPI_INSTANCE_ID=instance_id
ZAPI_TOKEN=token