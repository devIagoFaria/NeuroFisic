import pytest
import pandas as pd

from app.services.agrupamento_service import AgrupamentoService


def criar_dataframe():

    return pd.DataFrame({
        "avaliacao_id": [1, 2, 3, 4, 5, 6],
        "paciente_id": [1, 2, 3, 4, 5, 6],
        "data_avaliacao": pd.to_datetime(
            ["2026-01-01"] * 6
        ),
        "ravlt_a1": [2, 3, 2, 12, 13, 12],
        "ravlt_a5": [3, 4, 3, 13, 14, 13]
    })


# TU09 - Formação dos agrupamentos
def test_formacao_grupos():

    df = criar_dataframe()

    resultado = AgrupamentoService.executar(
        df,
        ["ravlt_a1", "ravlt_a5"],
        quantidade_grupos=2
    )

    quantidades = sorted(
        grupo["quantidade"]
        for grupo in resultado["resumo"]
    )

    print("\nTU09 - Formação dos agrupamentos")
    print("Quantidade de grupos esperada: 2")
    print(f'Quantidade de grupos observada: {resultado["quantidade_grupos"]}')
    print("Quantidade de registros esperada: 6")
    print(f'Quantidade de registros observada: {resultado["quantidade_registros"]}')
    print("Distribuição esperada: [3, 3]")
    print(f"Distribuição observada: {quantidades}")

    assert resultado["quantidade_grupos"] == 2
    assert resultado["quantidade_registros"] == 6
    assert len(resultado["resumo"]) == 2
    assert quantidades == [3, 3]


# TU10 - Coeficiente de silhueta
def test_coeficiente_silhueta():

    df = criar_dataframe()

    resultado = AgrupamentoService.executar(
        df,
        ["ravlt_a1", "ravlt_a5"],
        quantidade_grupos=2
    )

    print("\nTU10 - Coeficiente de silhueta")
    print("Resultado esperado: maior que 0.8 e menor ou igual a 1")
    print(f'Resultado observado: {resultado["silhueta"]}')

    assert 0.8 < resultado["silhueta"] <= 1


# TU11 - Dados insuficientes
def test_agrupamento_dados_insuficientes():

    df = criar_dataframe().head(2)

    print("\nTU11 - Agrupamento com dados insuficientes")
    print(f"Quantidade de pacientes: {len(df)}")
    print("Quantidade de grupos solicitada: 3")
    print("Resultado esperado: impedir a execução")

    with pytest.raises(ValueError, match="mais pacientes") as erro:

        AgrupamentoService.executar(
            df,
            ["ravlt_a1", "ravlt_a5"],
            quantidade_grupos=3
        )

    print(f"Resultado observado: {erro.value}")


# TU12 - Quantidade inválida de grupos
def test_quantidade_invalida_grupos():

    df = criar_dataframe()

    print("\nTU12 - Quantidade inválida de grupos")
    print("Quantidade de grupos solicitada: 1")
    print("Quantidade permitida: entre 2 e 6")
    print("Resultado esperado: impedir a execução")

    with pytest.raises(ValueError, match="entre 2 e 6") as erro:

        AgrupamentoService.executar(
            df,
            ["ravlt_a1", "ravlt_a5"],
            quantidade_grupos=1
        )

    print(f"Resultado observado: {erro.value}")


# TU13 - Reprodutibilidade
def test_reprodutibilidade():

    df = criar_dataframe()

    resultado_1 = AgrupamentoService.executar(
        df,
        ["ravlt_a1", "ravlt_a5"],
        quantidade_grupos=2
    )

    resultado_2 = AgrupamentoService.executar(
        df,
        ["ravlt_a1", "ravlt_a5"],
        quantidade_grupos=2
    )

    print("\nTU13 - Reprodutibilidade")
    print("Resultado esperado: duas execuções idênticas")
    print(f'Silhueta da primeira execução: {resultado_1["silhueta"]}')
    print(f'Silhueta da segunda execução: {resultado_2["silhueta"]}')
    print(f'Grupos da primeira execução: {resultado_1["resumo"]}')
    print(f'Grupos da segunda execução: {resultado_2["resumo"]}')
    print(f"Resultados idênticos: {resultado_1 == resultado_2}")

    assert resultado_1 == resultado_2