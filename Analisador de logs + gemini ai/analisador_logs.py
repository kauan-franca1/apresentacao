"""
Analisador de Logs com Diagnóstico via IA (Gemini)
---------------------------------------------------
Varre arquivos de log de servidor, filtra por período de tempo, rankeia os
erros mais frequentes (ERROR, Exception, ORA-XXXXX) e envia um resumo para o
Gemini gerar um diagnóstico técnico com causa raiz e sugestões de mitigação.

Uso:
    1. Defina a variável de ambiente GEMINI_API_KEY (ou informe quando solicitado).
    2. Ajuste a lista `arquivos_para_analisar` no bloco __main__.
    3. Execute: python analisador_logs.py
"""

import os
import re
from collections import Counter
from datetime import datetime

from google import genai

# ==========================================
# Configurações Iniciais e Cliente Gemini
# ==========================================
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    api_key = input("Insira sua API Key do Gemini: ")


# ==========================================
# Funções de Processamento de Log
# ==========================================
def extrair_data_hora(linha):
    """Tenta extrair a data e hora do formato padrão de logs de servidor."""
    match = re.search(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})', linha)
    if match:
        try:
            return datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S')
        except ValueError:
            return None
    return None


def analisar_arquivos_log(caminhos_arquivos, filtro_inicio=None, filtro_fim=None, linhas_contexto=3):
    """Varre os logs locais, filtra por tempo, rankeia erros e captura o contexto."""
    padrao_erro = re.compile(r'(ERROR|Exception|ORA-\d{5})', re.IGNORECASE)
    erros_encontrados = []
    detalhes_erros = []

    for caminho in caminhos_arquivos:
        print(f"\nProcessando arquivo: {caminho}...")
        try:
            with open(caminho, 'r', encoding='utf-8', errors='replace') as f:
                linhas = f.readlines()
                total_linhas = len(linhas)

                for idx, linha in enumerate(linhas):
                    data_hora_log = extrair_data_hora(linha)

                    if data_hora_log:
                        if (filtro_inicio and data_hora_log < filtro_inicio) or \
                           (filtro_fim and data_hora_log > filtro_fim):
                            continue

                    if padrao_erro.search(linha):
                        contexto = linhas[idx: min(idx + linhas_contexto + 1, total_linhas)]
                        bloco_erro = "".join(contexto)

                        erros_encontrados.append(linha.strip())
                        detalhes_erros.append(bloco_erro)

                    if idx > 0 and idx % 5000 == 0:
                        print(f"Lidas {idx}/{total_linhas} linhas...")

        except FileNotFoundError:
            print(f"Aviso: Arquivo não encontrado -> {caminho}")

    rank_erros = Counter(erros_encontrados).most_common(10)
    return rank_erros, detalhes_erros


# ==========================================
# Integração com a API do Gemini
# ==========================================
def gerar_diagnostico_ia(rank_erros, exemplos_contexto, api_key):
    """Envia o compilado de erros para o Gemini diagnosticar."""
    print("\nConectando à API do Gemini para gerar diagnóstico...")
    client = genai.Client(api_key=api_key)

    prompt = f"""
    Atue como um Engenheiro de Confiabilidade de Sistemas (SRE) e Analista de QA.
    Abaixo está o ranking dos erros mais frequentes encontrados nos logs do servidor, seguidos de exemplos com contexto.

    Faça um diagnóstico focado no troubleshooting geral. Identifique possíveis gargalos no banco de dados (ex: Locks),
    falhas de infraestrutura ou exceções de código (Oracle/Java).

    Ranking de Erros:
    {rank_erros}

    Exemplos de Contexto das Falhas:
    {exemplos_contexto[:5]} # Limitando para economizar tokens

    Forneça:
    1. A provável causa raiz dos erros mais críticos.
    2. Sugestão de passos técnicos para mitigação.
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        if "429" in str(e):
            return "Erro 429: Limite de requisições da API atingido. Tente novamente em alguns minutos."
        return f"Erro ao contatar a API do Gemini: {e}"


# ==========================================
# Execução Principal do Script
# ==========================================
if __name__ == "__main__":
    # 1. Defina aqui os caminhos para os seus arquivos de log locais
    arquivos_para_analisar = ["server.log", "outro_log.txt"]

    # 2. Defina os filtros de data/hora se necessário (ou deixe como None para ler tudo)
    # Exemplo: filtro_inicio = datetime(2026, 3, 1, 0, 0, 0)
    filtro_inicio = None
    filtro_fim = None

    print("Iniciando Analisador de Logs...")
    rank_erros, detalhes_erros = analisar_arquivos_log(
        arquivos_para_analisar,
        filtro_inicio=filtro_inicio,
        filtro_fim=filtro_fim
    )

    if not rank_erros:
        print("\nNenhum erro encontrado nos arquivos ou no período selecionado!")
    else:
        print("\n" + "=" * 50)
        print("🔥 TOP 10 ERROS MAIS FREQUENTES 🔥")
        print("=" * 50)
        for erro, qtd in rank_erros:
            print(f"[{qtd}x] {erro}")

        print("\n" + "=" * 50)
        print("🤖 DIAGNÓSTICO AUTOMATIZADO (GEMINI)")
        print("=" * 50)
        diagnostico = gerar_diagnostico_ia(rank_erros, detalhes_erros, api_key)
        print("\n" + diagnostico)
