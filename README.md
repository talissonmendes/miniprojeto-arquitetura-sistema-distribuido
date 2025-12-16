# 💱 Sistema de Cotações de Moedas Distribuído (HTTP/REST)

Este projeto implementa um **sistema distribuído cliente-servidor** para fornecimento de cotações de moedas em tempo real (simulado).

Desenvolvido em **Python**, o sistema utiliza a arquitetura **REST** sobre **HTTP** para comunicação, garantindo interoperabilidade e facilidade de acesso. O servidor gerencia o estado das cotações em memória com suporte a **concorrência** e **atualizações periódicas**, enquanto o cliente consome esses dados através de comandos simples no terminal.

## 🏛️ Arquitetura e Tecnologias

O projeto foi construído seguindo o modelo **Requisição/Resposta** (Request/Response), utilizando as seguintes tecnologias e conceitos:

* **Linguagem:** Python
* **Servidor:** Framework **Flask** (para expor a API RESTful).
* **Cliente:** Biblioteca **Requests** (para consumo da API).
* **Concorrência:** Uso de `threading` e `Lock` para permitir atualizações de cotações em background enquanto atende requisições HTTP simultaneamente sem condições de corrida (*race conditions*).
* **Protocolo:** HTTP sobre TCP (garantindo a entrega confiável dos dados).

## 🚀 Funcionalidades

O sistema oferece as seguintes capacidades:

1.  **Monitoramento em Tempo Real:** As taxas de câmbio são atualizadas automaticamente pelo servidor a cada 5 segundos (simulação de mercado).
2.  **Listagem de Moedas (`LIST`):** Exibe todas as moedas disponíveis e suas taxas em relação a uma moeda base (padrão USD).
3.  **Consulta de Taxa (`RATE`):** Consulta a taxa de câmbio específica entre duas moedas (ex: USD para BRL).
4.  **Conversão de Valores (`CONVERT`):** Realiza o cálculo de conversão de um valor monetário de uma moeda para outra.

## 📋 Pré-requisitos

Para executar este projeto, certifique-se de ter o seguinte ambiente configurado:

* **Python 3.8** ou superior.
* Bibliotecas externas instaladas:
    * `flask`
    * `requests`

## 📦 Instalação

1.  Clone este repositório ou baixe os arquivos:
    ```bash
    git clone [https://github.com/seu-usuario/seu-repo.git](https://github.com/seu-usuario/seu-repo.git)
    cd seu-repo
    ```

2.  Instale as dependências necessárias utilizando o `pip`:
    ```bash
    pip install flask requests
    ```

## 🛠️ Como Rodar

Como é um sistema cliente-servidor, você precisará de **dois terminais** abertos: um para rodar o servidor e outro para o cliente.

### Passo 1: Iniciar o Servidor
No primeiro terminal, execute o servidor. Ele ficará escutando na porta **15000**.

```bash
python server.py
```

Você verá a mensagem: `[SERVIDOR] Servidor HTTP de cotações iniciado na porta 15000`
*(O log do Flask indicará a porta configurada)*

### Passo 2: Iniciar o Cliente
Em um segundo terminal, execute o cliente:

```bash
python client.py
```

## 🪙 Moedas Disponíveis

O sistema suporta as seguintes moedas:

- **USD** - Dólar Americano
- **BRL** - Real Brasileiro
- **EUR** - Euro
- **GBP** - Libra Esterlina
- **JPY** - Iene Japonês
- **CAD** - Dólar Canadense
- **AUD** - Dólar Australiano
- **CHF** - Franco Suíço
- **CNY** - Yuan Chinês
- **MXN** - Peso Mexicano

## 💻 Guia de Uso (Comandos do Cliente)

Ao iniciar o `client.py`, você verá um prompt `>>>`. Utilize os comandos descritos abaixo.

### Comandos Disponíveis

* **Listar Cotações**
    * Comando: `LIST [MOEDA_BASE]`
    * Exemplo: `LIST` ou `LIST BRL`

* **Ver Taxa Específica**
    * Comando: `RATE <ORIGEM> <DESTINO>`
    * Exemplo: `RATE USD BRL`

* **Converter Valor**
    * Comando: `CONVERT <ORIGEM> <DESTINO> <VALOR>`
    * Exemplo: `CONVERT EUR BRL 100`

* **Sair**
    * Comando: `QUIT`
    * Exemplo: `QUIT`

---

### Exemplos de Saída

**1. Consultar taxa**

Entrada:
```plaintext
>>> RATE USD BRL
```

Saída:
```
{ "destination": "BRL",   "origin": "USD",  "rate": 4.95 }
```

**2. Converter valor**

Entrada:
```plaintext
>>> CONVERT USD BRL 100
```
Saída:
```
{'converted_value': 495.0, 'destination': 'BRL', 'origin': 'USD', 'original_value': 100.0}
```

## 📂 Estrutura do Projeto
`server.py`: Código do servidor Flask. Contém a lógica de simulação de mercado (`update_rates`), controle de concorrência (`lock`) e os endpoints da API.

`client.py`: Interface de linha de comando (CLI) que envia requisições HTTP para o servidor e formata a resposta JSON para o usuário.

```
├── server.py    # Código do servidor Flask (API e lógica de cotação)
├── client.py    # Código do cliente CLI (Interface de usuário)
└── README.md    # Documentação do projeto
```
