import os
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

resposta = supabase.table("contacts").select("*").limit(3).execute()
contatos = resposta.data

url_zapi = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"

for contato in contatos:
    nome = contato.get("name")
    telefone_s = contato.get("phone")
    
    if not nome or not telefone_s:
        continue
        
    telefone = telefone_s.replace("-", "").replace(" ", "").replace("+", "")
    mensagem = f"Olá, {nome} tudo bem contigo?"
    
    payload = {
        "phone": telefone,
        "message": mensagem
    }
    
    try:
        req = requests.post(url_zapi, json=payload)
        req.raise_for_status()
        print(f"Enviado para {nome}")
    except Exception as e:
        print(f"Erro no {nome}: {e}")