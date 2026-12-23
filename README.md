# Projeto ETL — Cotação de Criptomoedas

## Sobre

Este projeto implementa um pipeline ETL em Python para coletar, transformar, armazenar e visualizar dados de cotação de criptomoedas.

O processo atual funciona da seguinte forma:

1. **Extração:** consulta o preço atual do Bitcoin na API da Coinbase.
2. **Transformação:** consulta a cotação USD/BRL na AwesomeAPI e calcula o valor da criptomoeda em reais.
3. **Carga:** cria uma tabela no banco MySQL e adiciona os dados por meio do SQLAlchemy e PyMySQL.
4. **Visualização:** apresenta os dados armazenados em gráficos com Streamlit e Plotly.

A coleta é executada em um loop a cada cinco segundos, embora algumas mensagens do código indiquem intervalos diferentes.

## Estrutura de pastas

```text
etl_project/
├── pyproject.toml          # Configuração do projeto Poetry e dependências
├── poetry.lock             # Versões exatas das dependências
├── README.md               # Documentação do projeto
├── src/
│   └── etl_project/
│       ├── __init__.py     # Inicialização do pacote
│       ├── conection.py    # Conexão SQLAlchemy e criação da tabela
│       ├── etl.py          # Execução das etapas de extração, transformação e carga
│       └── stream-lit-etl.py # Aplicação Streamlit para visualização
└── tests/
    └── __init__.py         # Diretório reservado para testes
```

## Dependências e Tecnologias

### Linguagem e gerenciamento

- Python 3.13 ou superior
- Poetry

### Processamento e APIs

- Pandas
- NumPy
- Requests
- python-dotenv
- pyarrow
- openpyxl

### Banco de dados

- MySQL
- SQLAlchemy
- PyMySQL

### Visualização

- Streamlit
- Plotly

As dependências declaradas no projeto podem ser consultadas em `pyproject.toml`.

## Como executar

### 1. Pré-requisitos

- Python 3.13 ou superior
- Poetry instalado
- Servidor MySQL disponível
- Banco de dados criado
- Conexão com a internet para acessar as APIs

### 2. Instalar as dependências

Na raiz do projeto, execute:

```bash
poetry install
```

### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto. O arquivo não deve ser enviado ao repositório.

Exemplo:

```dotenv
DB_HOST=<host>
DB_PORT=<port>
DB_NAME=<database>
DB_USER=<usuario>
DB_PASSWORD=<senha>
DB_TABLE=<tabela>
```

Variáveis utilizadas pelo projeto:

- `DB_HOST`: endereço do servidor MySQL.
- `DB_PORT`: porta do MySQL.
- `DB_NAME`: nome do banco de dados.
- `DB_USER`: usuário do banco.
- `DB_PASSWORD`: senha do banco.
- `DB_TABLE`: nome da tabela usado pelo processo de carga e pelo código atual da conexão.

### 4. Executar o processo ETL

Em um terminal, execute:

```bash
poetry run python src/etl_project/etl.py
```

O processo continuará consultando as APIs e inserindo dados até ser interrompido com `Ctrl+C`.

### 5. Executar o painel Streamlit

Com o processo ETL em execução ou após algum dado já ter sido inserido no banco, abra outro terminal e execute:

```bash
poetry run streamlit run src/etl_project/stream-lit-etl.py
```

O painel ficará disponível no endereço informado pelo Streamlit, normalmente em `http://localhost:8501`.

<!-- ## Issues/problemas que serão solucionados

- [ ] Transformar o código em módulos executáveis com funções `main()` em vez de iniciar o loop durante a importação.

- [ ] Validar respostas das APIs, incluindo status HTTP, dados ausentes e formatos inesperados.

- [ ] Adicionar timeout e tratamento de falhas nas requisições HTTP.

- [ ] Implementar um intervalo configurável e padronizar a frequência de atualização entre ETL e painel.

- [ ] Corrigir e padronizar nomes de funções, parâmetros e comentários.

- [ ] Remover o uso do `time.sleep(5)` dentro do Streamlit ou substituir por uma estratégia própria de atualização.

- [ ] Criar testes unitários e de integração para extração, transformação, conexão e carga.

- [ ] Configurar `pytest` e ferramentas de qualidade, como lint e cobertura de testes.

- [ ] Completar a configuração de empacotamento e documentar os comandos oficiais do projeto.

- [ ] Adicionar `.env.example` para facilitar a configuração sem expor credenciais reais.

- [ ] Documentar o esquema da tabela e a origem dos dados.

- [ ] Tratar situações em que o banco não exista ou não esteja acessível no momento da inicialização. -->
