# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo",
#     "numpy==2.4.6",
#     "scikit-learn==1.8.0",
# ]
# ///
import marimo

__generated_with = "0.23.5"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np

    # Dados fictícios para testar os modelos
    X_data = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
    y_data = np.array([0, 0, 1, 1])
    return X_data, mo, y_data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Abordagem Inicial

    A abordagem abaixo utiliza uma estrutura de `if/elif/else` para instanciar modelos. É uma solução direta que funciona perfeitamente bem para cenários pequenos.

    No entanto, à medida que o projeto cresce, ela pode apresentar algumas limitações de design de software:

    - **Acoplamento**: A função precisa importar e conhecer a implementação de todos os modelos possíveis.
    - **Manutenção (Princípio do Aberto/Fechado - OCP)**: Se quisermos adicionar um novo modelo (ex: `SVC`), precisaremos alterar o código interno dessa função para adicionar um novo `elif`. Idealmente, queremos adicionar novos comportamentos sem modificar as funções centrais que já estão testadas e funcionando.
    """)
    return


@app.cell
def _(X_data, y_data):
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.neighbors import KNeighborsClassifier

    def train_model_v1(model_name, X_train, y_train):
        if model_name == "logistic":
            model = LogisticRegression()
        elif model_name == "random_forest":
            model = RandomForestClassifier()
        elif model_name == "knn":
            model = KNeighborsClassifier()
        else:
            raise ValueError(f"Modelo '{model_name}' não suportado")

        # O modelo é instanciado e treinado perfeitamente aqui
        model.fit(X_train, y_train)
        return model

    # Exemplo de uso:
    modelo_inicial = train_model_v1("logistic", X_data, y_data)
    modelo_inicial
    return LogisticRegression, RandomForestClassifier


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Alternativa com Injeção de Dependência

    Como em Python as classes e funções são cidadãos de primeira classe (*first-class citizens*), podemos simplificar a arquitetura utilizando a própria classe do modelo (ou uma função construtora) como nossa "fábrica".

    Em vez de passarmos uma *string* para que uma função interna decida o que criar, passamos diretamente o **construtor do modelo** como argumento.

    **Benefícios dessa abordagem no contexto Python:**
    - **Aderência ao OCP**: A função de treino não precisa ser alterada ao adicionarmos novos modelos. Ela se mantém fechada para modificação, mas aberta para extensão.
    - **Simplicidade**: Remove a necessidade de estruturas intermediárias ou condicionais extensas, aproveitando o comportamento dinâmico e natural da linguagem.
    - **Flexibilidade**: Permite repassar parâmetros (`**kwargs`) diretamente para a construção do modelo. Assim, é possível injetar algoritmos do `sklearn`, funções customizadas ou *Pipelines* inteiros com enorme facilidade, como demonstrado a seguir.
    """)
    return


@app.function
def train_model_v2(model_factory, X_train, y_train, **kwargs):
    # A responsabilidade de saber QUAL modelo criar foi removida daqui.
    # A função apenas recebe a "fábrica" via injeção de dependência e treina.
    print(f"Instanciando modelo usando a fábrica: {model_factory.__name__}")

    model = model_factory(**kwargs)
    model.fit(X_train, y_train)

    return model


@app.cell
def _(RandomForestClassifier, X_data, y_data):
    # Exemplo 1: Passando a classe do Scikit-Learn diretamente e usando kwargs
    modelo_rf = train_model_v2(
        model_factory=RandomForestClassifier,
        X_train=X_data,
        y_train=y_data,
        n_estimators=100,
        class_weight="balanced",
    )
    modelo_rf
    return


@app.cell
def _(LogisticRegression, X_data, y_data):
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler

    # Exemplo 2: Passando uma função construtora customizada (ex: com Pipeline de dados)
    def create_scaled_logistic(**kwargs):
        return Pipeline(
            [
                ("scaler", StandardScaler()),
                ("lr", LogisticRegression(class_weight="balanced", **kwargs)),
            ]
        )

    modelo_pipe = train_model_v2(
        model_factory=create_scaled_logistic,
        X_train=X_data,
        y_train=y_data,
        C=0.5,
    )
    modelo_pipe
    return


if __name__ == "__main__":
    app.run()
