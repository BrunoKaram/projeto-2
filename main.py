import os
from dotenv import load_dotenv
from groq import Groq

# 1. Carrega o arquivo .env
load_dotenv()

# 2. Inicializa o cliente Groq
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def testar_ia():
    print("--- Iniciando Teste de Conexão Groq ---")
    try:
        # 3. Chamada para a API
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile", # Modelo estável e rápido
            messages=[
                {
                    "role": "user",
                    "content": "Olá! Se você está recebendo isso, responda apenas: 'A IA está viva e operando de dentro do container!'"
                }
            ],
            temperature=0.5,
            max_tokens=100,
        )

        # 4. Exibe a resposta
        print("\nResposta da IA:")
        print(completion.choices[0].message.content)
        print("\n--- Teste Concluído com Sucesso ---")

    except Exception as e:
        print(f"\n[ERRO]: Ocorreu um problema na comunicação:")
        print(e)

if __name__ == "__main__":
    testar_ia()