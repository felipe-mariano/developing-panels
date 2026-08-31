# PARTE 2: Código blindado (Substitua todo o seu atualiza_painel.py por este)

import os
import requests
import json
from dotenv import load_dotenv

# Descobre EXATAMENTE a pasta onde este script (atualiza_painel.py) mora
PASTA_DO_SCRIPT = os.path.dirname(os.path.abspath(__file__))

# Constrói o caminho seguro para o .env e carrega o cofre
caminho_env = os.path.join(PASTA_DO_SCRIPT, ".env")
load_dotenv(caminho_env)

MEU_TOKEN = os.getenv("CLICKUP_API_TOKEN")
TAREFA_PAI = "86ad4wqgq"
URL = f"https://api.clickup.com/api/v2/task/{TAREFA_PAI}?include_subtasks=true"

cabecalho = {
    "Authorization": MEU_TOKEN,
    "Content-Type": "application/json"
}

print("⏳ Buscando os dados mais recentes das regionais no ClickUp...")

try:
    resposta = requests.get(URL, headers=cabecalho)
    resposta.raise_for_status() 
    
    dados = resposta.json()
    subtarefas = dados.get('subtasks', [])
    
    # 3. O SEGREDO DA ARQUITETURA: 
    # Força a criação do arquivo JSON exatamente dentro da PASTA_DO_SCRIPT
    caminho_arquivo = os.path.join(PASTA_DO_SCRIPT, "dados_regionais.json")
    
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(subtarefas, arquivo, ensure_ascii=False, indent=4)
        
    print(f"✅ SUCESSO! As {len(subtarefas)} regionais foram atualizadas.")
    print(f"📂 Arquivo salvo em segurança na pasta: paineis-gestao")

except Exception as erro:
    print(f"❌ Ops, deu erro na comunicação: {erro}")