🚀 Projeto 2: Chat IA com Interface Web (Docker + Streamlit + Groq)
📝 Descrição
Este projeto consiste na criação de um ambiente isolado (container) para o desenvolvimento de uma aplicação de Inteligência Artificial. O objetivo principal foi separar completamente as dependências do projeto (Python, Bibliotecas e Chaves) do sistema operacional hospedeiro (Windows), utilizando o Docker como "cela" de desenvolvimento.

O projeto permite interagir com os modelos da Groq Cloud através de uma interface chat amigável, garantindo que as credenciais sensíveis nunca sejam expostas.

🛠️ Tecnologias Utilizadas
Docker: Para criação e isolamento do ambiente (Containerização).

Python 3.12-slim: Linguagem base (versão leve).

Streamlit: Framework para criação da interface web do chat.

Groq SDK: Biblioteca para comunicação com a API de IA.

python-dotenv: Gestão de variáveis de ambiente e segurança.

VS Code (Dev Containers): Para codificação direta dentro do ambiente Linux.

📖 Passo a Passo e Explicação Técnica

1. Construção da Infraestrutura (Dockerfile)
   O Dockerfile é a receita da nossa imagem. Cada comando cria uma camada:

FROM python:3.12-slim: Define a imagem base.

WORKDIR /app: Define onde os comandos serão executados dentro do Linux.

RUN pip install...: Instala as bibliotecas groq, python-dotenv e streamlit.

EXPOSE 8501: Informa ao Docker que a aplicação web rodará nessa porta.

2. Ciclo de Vida do Container
   Comandos usados no PowerShell:

PowerShell

# Cria a imagem com o nome 'image-2'

docker build -t image-2 .

# -v: (Volume) Espelha sua pasta do Windows para dentro do Linux

docker run -d --name container-2 -p 8501:8501 -v "${PWD}:/app" image-2

# Cria e roda o container

-d: Roda em segundo plano

# --name: Nomeia o container

-p 8501:8501: (Port Forwarding) Mapeia a porta do container para o seu Windows

3. Conexão VS Code -> Container (Dev Containers)
   Para programar "dentro" do isolamento:

Instalada a extensão Dev Containers.

Comando F1 > Dev Containers: Attach to Running Container.

Isso permite que o VS Code use o Python e as bibliotecas que estão dentro do Linux, eliminando a necessidade de instalar qualquer coisa no Windows.

4. Sistema de Port Forwarding (Túnel)
   Como o Streamlit roda dentro do Linux isolado, ele ficaria inacessível para o navegador do Windows.

O comando -p 8501:8501 cria uma ponte.

Quando você acessa localhost:8501 no Chrome/Edge, o Windows redireciona a requisição para dentro do container, onde o app.py está servindo a interface.

5. Execução do Aplicativo
   Dentro do terminal do container (via VS Code ou docker exec):

Bash
streamlit run app.py 6. Gestão de Código e Versão (Git)
Comandos usados para salvar o projeto com segurança:

PowerShell
git init # Inicia o rastreamento
git add . # Adiciona arquivos (respeitando o .gitignore)
git commit -m "Upgrade: Chat IA" # Salva o estado atual
git push origin main # Envia para a nuvem (GitHub)
Importante: O arquivo .env foi citado no .gitignore, logo, as chaves de API nunca foram enviadas para o GitHub, mantendo a segurança do projeto.

📂 Estrutura de Pastas
Plaintext
D:\DevOps\ProjetosDocker\projeto-2\
├── .gitignore # Filtro de arquivos (ignora o .env)
├── .env # Chaves secretas (não vai para o GitHub)
├── .env.example # Modelo para outros usuários
├── Dockerfile # Receita da imagem
├── main.py # Script de teste (backend)
├── app.py # Interface do chat (frontend)
└── README.md # Esta documentação
