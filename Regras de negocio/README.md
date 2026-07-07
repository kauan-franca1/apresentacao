# Evento Programável Java — Central de Compras (Sankhya ERP)

Evento Programável Java desenvolvido para o **ERP Sankhya**, usado na tela
**Central de Compras**. O evento preenche automaticamente os campos
**Finalidade da Operação** (`FINOPER`) e **Natureza** (`NATUREZA`) no
cabeçalho da tela, com base no valor selecionado em **Tipo de Operação**
(`TIPOPER`) — eliminando preenchimento manual e evitando inconsistências
fiscais no lançamento das operações de compra.

## Contexto

Na Central de Compras, cada tipo de operação (compra para revenda,
transferência entre filiais, devolução, etc.) exige uma combinação
específica de Finalidade da Operação e Natureza da Operação para que a nota
seja gerada corretamente do ponto de vista fiscal. Este evento automatiza
essa regra diretamente no momento da inserção/atualização do registro,
antes da persistência (`beforeInsert` / `beforeUpdate`).

## Regras implementadas

| Tipo Operação (`TIPOPER`) | Finalidade (`FINOPER`) | Natureza (`NATUREZA`) |
|---------------------------|------------------------|------------------------|
| 2000                       | 13                      | 3010100                 |
| 2001                       | 33                      | 3010200                 |
| 2020                       | 14                      | 0                        |

> Os códigos acima são específicos do ambiente Sankhya da Neosolar e devem
> ser revisados/ajustados conforme o dicionário de dados de cada instalação.

## Estrutura do projeto

```
sankhya-central-compras-evento/
├── src/main/java/br/com/neosolar/evento/
│   └── CentralComprasCabecalhoEvento.java
├── libs/                  # JARs do Sankhya (não versionados, ver abaixo)
├── pom.xml
├── .gitignore
└── README.md
```

## Compilação

As bibliotecas do Sankhya (`com.sankhya.*`) são proprietárias e não estão
disponíveis em repositórios públicos Maven. Para compilar localmente:

1. Copie os JARs do Sankhya necessários (ex.: `sankhya-jape.jar`,
   `sankhya-extensions.jar`) — normalmente encontrados na instalação do
   servidor de aplicação Sankhya — para a pasta `libs/` deste projeto.
2. Rode:

   ```bash
   mvn clean package
   ```

Em ambiente de produção, essas classes já estão disponíveis em tempo de
execução pelo próprio servidor Sankhya; o `pom.xml` aqui serve apenas para
possibilitar a compilação e leitura do código fora do ambiente do ERP.

## Implantação no Sankhya

1. Compile a classe (ou apenas gere o `.class`) e cadastre-a como **Evento
   Programável Java** na entidade correta da Central de Compras, pelo
   **Configurador** do Sankhya.
2. Confirme os nomes reais dos campos (`TIPOPER`, `FINOPER`, `NATUREZA`) no
   dicionário de dados da entidade utilizada pela tela, pois podem variar
   entre instalações/versões do ERP.

## Fora do escopo

Este evento não trata da tela abrir em branco por padrão — isso é
configuração de tela / valor padrão de campo, não evento de persistência.

## Licença

MIT
