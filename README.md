# 🕵️‍♂️ Análise de Documentos Anti-Fraude com Azure AI

Este projeto realiza análise de documentos para detecção de fraudes, utilizando os serviços de Inteligência Artificial do Azure. 🤖

## ✨ Funcionalidades

* **Análise de Documentos**: Extrai informações de documentos de identidade, cartões de crédito, etc.
* **Detecção de Fraude**: Utiliza algoritmos para identificar possíveis fraudes nos documentos.
* **Armazenamento Seguro**: Integração com Azure Blob Storage para armazenamento seguro dos documentos.

## 🛠️ Tecnologias Utilizadas

* 🐍 Python
* ☁️ Azure Document intelligence
* 📦 Azure Blob Storage

## 🚀 Como Começar

### Pré-requisitos

* [Python 3.8+](https://www.python.org/downloads/)
* Uma conta no [Azure](https://azure.microsoft.com/) com uma assinatura ativa.

### Instalação

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/seu-usuario/-Analise_Documentos_Anti-fraude_com_AzureAI.git
   cd -Analise_Documentos_Anti-fraude_com_AzureAI
   ```
2. **Crie e ative um ambiente virtual:**

   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. **Instale as dependências:**

   ```bash
   pip install -r src/requirements.txt
   ```
4. **Configure as variáveis de ambiente:**

   * Renomeie o arquivo `.env.example` para `.env`.
   * Adicione suas credenciais do Azure no arquivo `.env`.

### Execução

Para iniciar a aplicação, execute:

```bash
streamlit run .\app.py
```

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir uma issue ou enviar um pull request.
