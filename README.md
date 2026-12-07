## Geração dos dados sintéticos

Para a demonstração e validação funcional da aplicação NeuroPsico, foi desenvolvido um mecanismo de geração de dados sintéticos, permitindo a realização de análises estatísticas sem a utilização de informações de pacientes reais.

### Localização do script

O código responsável pela geração dos dados sintéticos está localizado no diretório `seeds` do projeto.

### Características da base de dados

- Quantidade de registros: 1.000 participantes fictícios.
- Variáveis demográficas: idade, sexo e anos de escolaridade.
- Instrumentos neuropsicológicos: RAVLT, TMT A/B e Fluência Verbal.
- Armazenamento: banco de dados SQLite.

### Parâmetros de geração

A geração dos dados considera relações previamente estabelecidas entre as variáveis demográficas e os resultados dos testes neuropsicológicos:

- Correlação positiva entre escolaridade e desempenho no RAVLT.
- Correlação negativa entre idade e desempenho no RAVLT.
- Correlação negativa entre o tempo de execução do TMT e o desempenho no RAVLT.
- Introdução de variações aleatórias para evitar relações perfeitamente lineares.
- Inclusão de aproximadamente 10% de casos excepcionais, permitindo representar participantes idosos com maior escolaridade e bom desempenho cognitivo.

### Dependências

Para executar o projeto, é necessário possuir o Python 3.12 e instalar as dependências utilizadas pela aplicação:

- Flask
- Flask-SQLAlchemy
- NumPy
- Pandas
- SciPy
- Scikit-learn
- Plotly

As dependências podem ser instaladas por meio do arquivo `requirements.txt`.

### Instruções de execução

1. Clonar o repositório do projeto.
2. Criar um ambiente virtual Python.
3. Ativar o ambiente virtual.
4. Instalar as dependências com o comando `pip install -r requirements.txt`.
5. Executar o script de geração dos dados sintéticos localizado no diretório `seeds`.
6. Iniciar a aplicação com o comando `python run.py`.
7. Acessar o painel de análises para visualizar os resultados.

### Finalidade e limitações

Os dados gerados possuem finalidade exclusivamente acadêmica e experimental, sendo utilizados para verificar o funcionamento dos mecanismos de estatística descritiva, correlação e agrupamento implementados na aplicação.

As relações estatísticas identificadas refletem os parâmetros estabelecidos durante a geração dos dados, não constituindo evidências clínicas ou descobertas científicas sobre populações reais.