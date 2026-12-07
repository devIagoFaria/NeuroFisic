import pytest
import pandas as pd
import numpy as np

from app.services.analise_service import AnaliseService


def criar_dataframe_estatistica(valores):

    colunas = {
        coluna: valores
        for metricas in AnaliseService.METRICAS.values()
        for coluna in metricas
    }

    return pd.DataFrame(colunas)


def criar_dataframe_correlacao(x, y):

    return pd.DataFrame({
        "paciente_id": range(1, len(x) + 1),
        "ravlt_a1": x,
        "ravlt_a5": y
    })


# TU01 - Média
def test_media():

    df = criar_dataframe_estatistica([2, 4, 6])

    resultado = (
        AnaliseService.calcular_estatisticas_descritivas(df)
    )

    assert resultado["RAVLT"][0]["media"] == 4


# TU02 - Mediana
def test_mediana():

    df = criar_dataframe_estatistica([1, 3, 5])

    resultado = (
        AnaliseService.calcular_estatisticas_descritivas(df)
    )

    assert resultado["RAVLT"][0]["mediana"] == 3


# TU03 - Variância amostral
def test_variancia():

    df = criar_dataframe_estatistica([2, 4, 6])

    resultado = (
        AnaliseService.calcular_estatisticas_descritivas(df)
    )

    assert resultado["RAVLT"][0]["variancia"] == 4


# TU04 - Correlação positiva perfeita
@pytest.mark.parametrize("metodo", ["pearson", "spearman"])
def test_correlacao_positiva(metodo):

    df = criar_dataframe_correlacao(
        [1, 2, 3, 4, 5],
        [2, 4, 6, 8, 10]
    )

    resultado = AnaliseService.calcular_correlacao(
        df,
        "ravlt_a1",
        "ravlt_a5",
        metodo
    )

    assert resultado["coeficiente"] == pytest.approx(1.0)


# TU05 - Correlação negativa perfeita
@pytest.mark.parametrize("metodo", ["pearson", "spearman"])
def test_correlacao_negativa(metodo):

    df = criar_dataframe_correlacao(
        [1, 2, 3, 4, 5],
        [10, 8, 6, 4, 2]
    )

    resultado = AnaliseService.calcular_correlacao(
        df,
        "ravlt_a1",
        "ravlt_a5",
        metodo
    )

    assert resultado["coeficiente"] == pytest.approx(-1.0)


# TU06 - Valores ausentes
def test_valores_ausentes():

    df = criar_dataframe_correlacao(
        [1, 2, np.nan, 4, 5],
        [2, 4, 6, 8, 10]
    )

    resultado = AnaliseService.calcular_correlacao(
        df,
        "ravlt_a1",
        "ravlt_a5",
        "pearson"
    )

    assert resultado["n"] == 4
    assert resultado["coeficiente"] == pytest.approx(1.0)


# TU07 - Variáveis constantes
def test_variavel_constante():

    df = criar_dataframe_correlacao(
        [5, 5, 5, 5, 5],
        [1, 2, 3, 4, 5]
    )

    with pytest.raises(ValueError, match="constante"):

        AnaliseService.calcular_correlacao(
            df,
            "ravlt_a1",
            "ravlt_a5",
            "spearman"
        )


# TU08 - Quantidade insuficiente de observações
def test_correlacao_dados_insuficientes():

    df = criar_dataframe_correlacao(
        [1, 2],
        [2, 4]
    )

    with pytest.raises(ValueError, match="três pares"):

        AnaliseService.calcular_correlacao(
            df,
            "ravlt_a1",
            "ravlt_a5",
            "spearman"
        )