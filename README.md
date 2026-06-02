# Refatoração: Factory Method vs Injeção de Dependência

Este repositório contém um exemplo didático em Python (usando o formato de notebook interativo [Marimo](https://marimo.io/)) que demonstra como refatorar uma estrutura clássica de criação de modelos baseada em `if/elif/else` para uma arquitetura mais limpa utilizando **Injeção de Dependência**. O exemplo tira proveito do fato de que em Python classes e funções são *first-class citizens* (cidadãos de primeira classe).

## Como executar

O arquivo foi configurado como um *script autônomo* contendo seus próprios metadados de dependência (PEP 723). Isso significa que você não precisa instalar bibliotecas localmente nem gerenciar um ambiente virtual (`venv`) de forma manual.

Basta ter o [uv](https://docs.astral.sh/uv/) instalado e rodar o comando abaixo no terminal:

```bash
uvx marimo edit factory_pra_criacao_modelos.py
```

O comando `uvx` irá temporariamente baixar o `marimo` e todas as dependências declaradas no cabeçalho do arquivo (`scikit-learn`, `polars`, etc.) e em seguida abrirá a interface do editor diretamente no seu navegador.
