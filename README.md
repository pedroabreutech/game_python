# Jogo Educativo de Python (Streamlit)

Este é um jogo educativo feito com **Streamlit**, focado em testar conhecimentos técnicos sobre a linguagem Python através de perguntas de múltipla escolha.

## Como executar

1. Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
# ou, no Windows:
# .venv\Scripts\activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Rode o aplicativo Streamlit:

```bash
streamlit run app.py
```

## Como jogar

- Escolha o **nível de dificuldade** (Fácil, Médio ou Difícil) e a **quantidade de perguntas** no menu inicial.  
- Clique em **"Começar o jogo"**.  
- Leia cada pergunta sobre Python e selecione a resposta correta entre as opções de múltipla escolha.  
- Clique em **Responder** para validar sua resposta e ver a explicação.  
- Ao final, você verá sua **pontuação**, **aproveitamento (%)** e **tempo total**.

## Níveis de dificuldade

- **Fácil**: Conceitos básicos de Python (sintaxe, tipos de dados, operadores, funções básicas)
- **Médio**: Estruturas de dados, métodos, list comprehensions, f-strings
- **Difícil**: Conceitos avançados (decorators, generators, context managers, duck typing)

## Funcionalidades

- ✅ Perguntas de múltipla escolha sobre Python
- ✅ Explicações detalhadas para cada resposta
- ✅ Sistema de pontuação e progresso
- ✅ Cronômetro para medir o tempo de jogo
- ✅ Feedback imediato após cada resposta

