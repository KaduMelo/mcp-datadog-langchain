import requests
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

# URL do Datadog Demo (apenas visualização, API não expõe dados reais sem chave)
DATADOG_DEMO_URL = "https://app.datadoghq.com/demo/livetail"

# Carrega variáveis do arquivo .env
load_dotenv()

# Recupera a API KEY do OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Exemplo de função para buscar dados públicos (simulação)
def get_public_datadog_logs():
    # Como a API pública não expõe dados reais, simulamos logs de exemplo
    logs = [
        {"timestamp": "2025-11-11T10:00:00Z", "message": "User login succeeded", "level": "info"},
        {"timestamp": "2025-11-11T10:01:00Z", "message": "Database connection error", "level": "error"},
        {"timestamp": "2025-11-11T10:02:00Z", "message": "API latency above threshold", "level": "warning"},
    ]
    return logs

# Exemplo de análise com LangChain
def analyze_logs_with_langchain(logs):
    llm = ChatOpenAI(temperature=0, openai_api_key=OPENAI_API_KEY)
    prompt = f"""Analise os logs abaixo e gere um resumo dos principais problemas e sugestões:
{logs}
"""
    result = llm.invoke([HumanMessage(content=prompt)])
    return result

def main():
    logs = get_public_datadog_logs()
    print("Logs coletados:", logs)
    analysis = analyze_logs_with_langchain(logs)
    print("\nAnálise LangChain:\n", analysis)

if __name__ == "__main__":
    main()
