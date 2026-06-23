# Gerenciamento de Pedidos - API com FastAPI, MongoDB, RabbitMQ e Kafka

Este projeto implementa uma API de gerenciamento de pedidos para modernização de arquitetura, utilizando banco de dados NoSQL e comunicação assíncrona via mensageria.

## Contexto
A aplicação foi desenvolvida para atender aos requisitos de uma empresa de comércio eletrônico que necessita de descentralização e resiliência através de eventos.

### Requisitos Atendidos:
- **API Framework**: FastAPI.
- **Persistência**: MongoDB (armazenamento de pedidos com status inicial `PENDENTE`).
- **Mensageria**:
    - **RabbitMQ**: Publicação de mensagem em fila ao criar um pedido.
    - **Kafka**: Publicação de evento em tópico ao criar um pedido.
- **Testes**: Automatizados com Pytest.
- **Infraestrutura**: Conteinerização completa com Docker Compose.

## Como Executar

O projeto utiliza Docker Compose para subir todos os serviços necessários (API, MongoDB, RabbitMQ, Kafka e Zookeeper) de forma unificada.

1. Certifique-se de ter o Docker e o Docker Compose instalados.
2. No diretório raiz do projeto, execute o seguinte comando:

```bash
docker compose up -d
```

A API estará disponível em: `http://localhost:8000`
A documentação interativa (Swagger) pode ser acessada em: `http://localhost:8000/docs`

## Executando os Testes

Para validar as funcionalidades de cadastro e listagem de pedidos, execute os testes automatizados dentro do container da API:

```bash
docker compose exec -it api python -m pytest
```

## Tecnologias Utilizadas

- **Python 3.x**
- **FastAPI**: Framework web moderno e rápido.
- **MongoDB**: Banco de dados orientado a documentos.
- **RabbitMQ**: Broker de mensagens para filas.
- **Apache Kafka**: Plataforma de streaming de eventos.
- **Docker & Docker Compose**: Orquestração de containers.
- **Pytest**: Framework de testes.

## Estrutura do Projeto

- `app/`: Código fonte da aplicação.
    - `main.py`: Ponto de entrada da API.
    - `routes/`: Definição dos endpoints.
    - `services/`: Lógica de integração com Kafka e RabbitMQ.
    - `models/` & `schemas/`: Definição de dados e validações.
    - `database.py`: Configuração de conexão com MongoDB.
    - `tests/`: Suite de testes automatizados.
- `Dockerfile`: Configuração da imagem da API.
- `docker-compose.yml`: Definição de todos os serviços da infraestrutura.
- `requirements.txt`: Dependências do projeto.
