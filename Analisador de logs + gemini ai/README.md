# Analisador de Logs com Diagnóstico via IA (Gemini)

Script em Python que varre arquivos de log de servidor, identifica e rankeia
os erros mais frequentes (`ERROR`, `Exception`, códigos Oracle `ORA-XXXXX`) e
envia um resumo para o **Gemini** gerar um diagnóstico técnico com causa raiz
provável e sugestões de mitigação — como se fosse um SRE analisando o
incidente.

## Funcionalidades

- Leitura de múltiplos arquivos de log de uma vez
- Filtro por período de data/hora (opcional)
- Ranking dos 10 erros mais frequentes
- Captura de contexto (linhas seguintes) de cada ocorrência de erro
- Diagnóstico automatizado gerado por IA (Gemini 2.5 Flash)

## Pré-requisitos

- Python 3.9+
- Uma API Key do [Google AI Studio](https://aistudio.google.com/) (Gemini)

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração

Defina sua chave de API como variável de ambiente:

```bash
export GEMINI_API_KEY="sua-chave-aqui"
```

Caso não seja definida, o script solicitará a chave interativamente ao rodar.

## Uso

1. Edite a lista `arquivos_para_analisar` no bloco `__main__` de
   `analisador_logs.py` com os caminhos dos seus arquivos de log:

   ```python
   arquivos_para_analisar = ["server.log", "outro_log.txt"]
   ```

2. (Opcional) Defina um filtro de período:

   ```python
   from datetime import datetime
   filtro_inicio = datetime(2026, 3, 1, 0, 0, 0)
   filtro_fim = datetime(2026, 3, 31, 23, 59, 59)
   ```

3. Execute o script:

   ```bash
   python analisador_logs.py
   ```

## Exemplo de saída

```
==================================================
🔥 TOP 10 ERROS MAIS FREQUENTES 🔥
==================================================
[42x] ERROR: ORA-00001 unique constraint violated
[17x] Exception: NullPointerException at ...

==================================================
🤖 DIAGNÓSTICO AUTOMATIZADO (GEMINI)
==================================================
1. Causa raiz provável: ...
2. Sugestão de mitigação: ...
```

## Estrutura do projeto

```
log-analyzer-ia/
├── analisador_logs.py   # Script principal
├── requirements.txt      # Dependências
├── .gitignore
└── README.md
```

## Observações

- Arquivos de log (`.log`, `.txt`) não são versionados por padrão (ver
  `.gitignore`), pois podem conter dados sensíveis de servidor.
- O modelo utilizado é o `gemini-2.5-flash`; pode ser ajustado na função
  `gerar_diagnostico_ia`.

## Licença

MIT
