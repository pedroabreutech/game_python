import random

import streamlit as st

# Banco de perguntas sobre Python
PYTHON_QUESTIONS = {
    "Fácil": [
        {
            "question": "Qual é o operador usado para exponenciação em Python?",
            "options": ["^", "**", "exp", "pow"],
            "correct": 1,
            "explanation": "O operador ** é usado para exponenciação em Python. Exemplo: 2**3 = 8"
        },
        {
            "question": "Qual função é usada para exibir texto no console em Python?",
            "options": ["print()", "display()", "show()", "output()"],
            "correct": 0,
            "explanation": "A função print() é usada para exibir texto no console."
        },
        {
            "question": "Como você declara uma lista vazia em Python?",
            "options": ["list()", "[]", "Ambas as opções", "Nenhuma das opções"],
            "correct": 2,
            "explanation": "Você pode criar uma lista vazia usando [] ou list()."
        },
        {
            "question": "Qual é o tipo de dado usado para representar texto em Python?",
            "options": ["str", "string", "text", "char"],
            "correct": 0,
            "explanation": "O tipo str é usado para representar strings (texto) em Python."
        },
        {
            "question": "Qual método é usado para adicionar um elemento ao final de uma lista?",
            "options": ["add()", "append()", "insert()", "push()"],
            "correct": 1,
            "explanation": "O método append() adiciona um elemento ao final da lista."
        },
        {
            "question": "Como você verifica o tipo de uma variável em Python?",
            "options": ["type()", "typeof()", "get_type()", "check_type()"],
            "correct": 0,
            "explanation": "A função type() retorna o tipo de uma variável."
        },
        {
            "question": "Qual é o resultado de: len('Python')?",
            "options": ["5", "6", "7", "Erro"],
            "correct": 1,
            "explanation": "A função len() retorna o número de caracteres. 'Python' tem 6 caracteres."
        },
        {
            "question": "Qual operador é usado para verificar se um valor está em uma lista?",
            "options": ["in", "contains", "has", "exists"],
            "correct": 0,
            "explanation": "O operador 'in' verifica se um valor está presente em uma sequência."
        },
        {
            "question": "Como você converte uma string para inteiro em Python?",
            "options": ["int()", "to_int()", "parseInt()", "convert_int()"],
            "correct": 0,
            "explanation": "A função int() converte uma string para inteiro."
        },
        {
            "question": "Qual é o índice do primeiro elemento em uma lista Python?",
            "options": ["0", "1", "-1", "primeiro"],
            "correct": 0,
            "explanation": "Em Python, os índices começam em 0, não em 1."
        },
    ],
    "Médio": [
        {
            "question": "Qual é a saída de: [x*2 for x in range(5)]?",
            "options": ["[0, 2, 4, 6, 8]", "[2, 4, 6, 8, 10]", "[1, 2, 3, 4, 5]", "Erro"],
            "correct": 0,
            "explanation": "List comprehension: range(5) = [0,1,2,3,4], então [0*2, 1*2, 2*2, 3*2, 4*2] = [0,2,4,6,8]"
        },
        {
            "question": "O que faz o método .get() em um dicionário Python?",
            "options": [
                "Retorna o valor da chave, ou None se não existir",
                "Retorna o valor da chave, ou levanta KeyError",
                "Adiciona uma nova chave",
                "Remove uma chave"
            ],
            "correct": 0,
            "explanation": "O método .get() retorna o valor da chave ou None (ou valor padrão) se a chave não existir, sem levantar erro."
        },
        {
            "question": "Qual é a diferença entre '==' e 'is' em Python?",
            "options": [
                "'==' compara valores, 'is' compara identidade",
                "'==' compara identidade, 'is' compara valores",
                "São equivalentes",
                "Nenhuma das opções"
            ],
            "correct": 0,
            "explanation": "'==' compara se os valores são iguais, enquanto 'is' verifica se são o mesmo objeto na memória."
        },
        {
            "question": "O que é um 'f-string' em Python?",
            "options": [
                "Uma string formatada com f'...'",
                "Uma função de formatação",
                "Um tipo de lista",
                "Um método de string"
            ],
            "correct": 0,
            "explanation": "f-strings (formatted string literals) permitem inserir expressões dentro de strings usando f'texto {variavel}'."
        },
        {
            "question": "Qual método é usado para remover espaços em branco no início e fim de uma string?",
            "options": ["trim()", "strip()", "remove()", "clean()"],
            "correct": 1,
            "explanation": "O método strip() remove espaços em branco (e outros caracteres) do início e fim da string."
        },
        {
            "question": "O que é uma tupla em Python?",
            "options": [
                "Uma sequência imutável",
                "Uma sequência mutável",
                "Um tipo de dicionário",
                "Uma função"
            ],
            "correct": 0,
            "explanation": "Uma tupla é uma sequência imutável de elementos, definida com parênteses: (1, 2, 3)."
        },
        {
            "question": "Qual é a saída de: 'Python'.upper()?",
            "options": ["PYTHON", "python", "Python", "Erro"],
            "correct": 0,
            "explanation": "O método .upper() converte todos os caracteres para maiúsculas."
        },
        {
            "question": "Como você itera sobre chaves e valores de um dicionário simultaneamente?",
            "options": [
                "for key, value in dict.items()",
                "for key, value in dict.iter()",
                "for key, value in dict.loop()",
                "for key, value in dict"
            ],
            "correct": 0,
            "explanation": "O método .items() retorna pares (chave, valor) que podem ser iterados."
        },
        {
            "question": "O que faz a função range(3, 10, 2)?",
            "options": [
                "Gera [3, 5, 7, 9]",
                "Gera [3, 4, 5, 6, 7, 8, 9]",
                "Gera [2, 4, 6, 8]",
                "Erro"
            ],
            "correct": 0,
            "explanation": "range(início, fim, passo): começa em 3, vai até 10 (exclusivo), incrementando de 2 em 2."
        },
        {
            "question": "Qual é a diferença entre .append() e .extend() em listas?",
            "options": [
                ".append() adiciona um elemento, .extend() adiciona múltiplos",
                ".extend() adiciona um elemento, .append() adiciona múltiplos",
                "São equivalentes",
                "Nenhuma das opções"
            ],
            "correct": 0,
            "explanation": ".append() adiciona um único elemento, enquanto .extend() adiciona todos os elementos de um iterável."
        },
    ],
    "Difícil": [
        {
            "question": "O que é um 'decorator' em Python?",
            "options": [
                "Uma função que modifica outra função",
                "Um tipo de variável",
                "Um método de classe",
                "Uma biblioteca"
            ],
            "correct": 0,
            "explanation": "Um decorator é uma função que recebe outra função como argumento e retorna uma função modificada."
        },
        {
            "question": "O que é um 'generator' em Python?",
            "options": [
                "Uma função que usa yield para produzir valores",
                "Um tipo de lista",
                "Uma função de criação de objetos",
                "Um método de iteração"
            ],
            "correct": 0,
            "explanation": "Um generator é uma função que usa yield para produzir valores sob demanda, economizando memória."
        },
        {
            "question": "Qual é a diferença entre __str__ e __repr__?",
            "options": [
                "__str__ é legível, __repr__ é ambíguo",
                "__repr__ é legível, __str__ é ambíguo",
                "São equivalentes",
                "__str__ é para debug, __repr__ é para display"
            ],
            "correct": 0,
            "explanation": "__str__ retorna uma representação legível para o usuário, __repr__ retorna uma representação ambígua (idealmente código Python válido)."
        },
        {
            "question": "O que é 'list comprehension' em Python?",
            "options": [
                "Sintaxe concisa para criar listas",
                "Um método de ordenação",
                "Uma função de filtragem",
                "Um tipo de loop"
            ],
            "correct": 0,
            "explanation": "List comprehension é uma sintaxe concisa para criar listas baseadas em iteráveis: [x*2 for x in range(10)]."
        },
        {
            "question": "Qual é a diferença entre *args e **kwargs?",
            "options": [
                "*args é para argumentos posicionais, **kwargs para nomeados",
                "**kwargs é para argumentos posicionais, *args para nomeados",
                "São equivalentes",
                "Nenhuma das opções"
            ],
            "correct": 0,
            "explanation": "*args coleta argumentos posicionais em uma tupla, **kwargs coleta argumentos nomeados em um dicionário."
        },
        {
            "question": "O que faz a função map() em Python?",
            "options": [
                "Aplica uma função a cada elemento de um iterável",
                "Cria um dicionário",
                "Filtra elementos",
                "Ordena uma lista"
            ],
            "correct": 0,
            "explanation": "map() aplica uma função a cada elemento de um iterável e retorna um objeto map."
        },
        {
            "question": "O que é 'duck typing' em Python?",
            "options": [
                "Se parece um pato e faz quack, é um pato (tipo implícito)",
                "Um tipo de variável",
                "Um método de herança",
                "Uma função de conversão"
            ],
            "correct": 0,
            "explanation": "Duck typing: se um objeto tem os métodos necessários, pode ser usado como se fosse do tipo esperado, sem verificação explícita de tipo."
        },
        {
            "question": "Qual é a diferença entre 'shallow copy' e 'deep copy'?",
            "options": [
                "Shallow copia referências, deep copia recursivamente",
                "Deep copia referências, shallow copia recursivamente",
                "São equivalentes",
                "Nenhuma das opções"
            ],
            "correct": 0,
            "explanation": "Shallow copy cria um novo objeto mas mantém referências aos objetos internos. Deep copy cria cópias recursivas de todos os objetos."
        },
        {
            "question": "O que é um 'context manager' em Python?",
            "options": [
                "Um objeto usado com 'with' para gerenciar recursos",
                "Um tipo de loop",
                "Uma função de contexto",
                "Um método de classe"
            ],
            "correct": 0,
            "explanation": "Context managers são objetos que implementam __enter__ e __exit__, usados com 'with' para gerenciar recursos (ex: arquivos)."
        },
        {
            "question": "Qual é a saída de: bool([]) e bool([0])?",
            "options": [
                "False, True",
                "True, False",
                "False, False",
                "True, True"
            ],
            "correct": 0,
            "explanation": "Lista vazia [] é False, mas [0] (lista com um elemento) é True, mesmo que o elemento seja 0."
        },
    ]
}


def init_session_state():
    """Inicializa variáveis de sessão padrão."""
    if "page" not in st.session_state:
        st.session_state.page = "menu"
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "question_number" not in st.session_state:
        st.session_state.question_number = 1
    if "current_question" not in st.session_state:
        st.session_state.current_question = None
    if "answer_feedback" not in st.session_state:
        st.session_state.answer_feedback = ""
    if "total_questions" not in st.session_state:
        st.session_state.total_questions = 10
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "Fácil"
    if "answered_questions" not in st.session_state:
        st.session_state.answered_questions = {}  # {question_number: {"answer": int, "correct": bool, "feedback": str}}
    if "questions_list" not in st.session_state:
        st.session_state.questions_list = []  # Lista de todas as perguntas geradas


def set_page(page_name: str):
    st.session_state.page = page_name
    if page_name == "jogo":
        reset_game()
    st.rerun()


def reset_game():
    st.session_state.score = 0
    st.session_state.question_number = 1
    st.session_state.current_question = None
    st.session_state.answer_feedback = ""
    st.session_state.answered_questions = {}
    st.session_state.questions_list = []
    # Selecionar perguntas aleatórias sem repetição
    all_questions = PYTHON_QUESTIONS.get(st.session_state.difficulty, PYTHON_QUESTIONS["Fácil"])
    num_questions = min(st.session_state.total_questions, len(all_questions))
    # Usar random.sample para garantir que não haja repetição
    selected_questions = random.sample(all_questions, num_questions)
    st.session_state.questions_list = selected_questions
    # Recalcular pontuação baseada nas respostas
    update_score()


def generate_python_question(difficulty: str):
    """Gera uma pergunta sobre Python de acordo com a dificuldade."""
    questions = PYTHON_QUESTIONS.get(difficulty, PYTHON_QUESTIONS["Fácil"])
    return random.choice(questions)


def get_or_create_question():
    """Obtém a pergunta atual da lista de perguntas geradas."""
    if st.session_state.question_number <= len(st.session_state.questions_list):
        return st.session_state.questions_list[st.session_state.question_number - 1]
    return None


def update_score():
    """Recalcula a pontuação baseada nas respostas corretas."""
    st.session_state.score = sum(
        1 for q_num, data in st.session_state.answered_questions.items()
        if data.get("correct", False) and data.get("answer", -1) != -1  # Não contar puladas
    )


def handle_answer(user_answer: int):
    """Processa a resposta do usuário e armazena o feedback."""
    question = get_or_create_question()
    if not question:
        return

    is_correct = user_answer == question["correct"]
    
    if is_correct:
        feedback = (
            f"✅ **Resposta correta!** Parabéns!\n\n"
            f"💡 **Explicação:** {question['explanation']}"
        )
    else:
        correct_option = question["options"][question["correct"]]
        user_option = question["options"][user_answer]
        feedback = (
            f"❌ **Resposta incorreta.**\n\n"
            f"📝 **Sua resposta:** {user_option}\n\n"
            f"✅ **Resposta correta:** {correct_option}\n\n"
            f"💡 **Explicação:** {question['explanation']}"
        )

    # Armazenar a resposta
    st.session_state.answered_questions[st.session_state.question_number] = {
        "answer": user_answer,
        "correct": is_correct,
        "feedback": feedback
    }
    
    # Recalcular pontuação
    update_score()


def render_header():
    st.markdown(
        """
        <style>
        .main-title {
            font-size: 2.4rem;
            font-weight: 800;
            text-align: center;
            color: #3776ab;
        }
        .subtitle {
            text-align: center;
            color: #555;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="main-title">🐍 Python em questões</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Teste seus conhecimentos sobre a linguagem Python!</p>',
        unsafe_allow_html=True,
    )
    st.markdown("---")


def render_menu():
    render_header()
    st.subheader("Configurações")

    col1, col2 = st.columns(2)
    with col1:
        st.session_state.difficulty = st.selectbox(
            "Nível de dificuldade",
            ["Fácil", "Médio", "Difícil"],
            index=["Fácil", "Médio", "Difícil"].index(st.session_state.difficulty),
        )
    with col2:
        st.session_state.total_questions = st.slider(
            "Quantidade de perguntas",
            min_value=5,
            max_value=30,
            value=st.session_state.total_questions,
            step=1,
        )

    st.write(
        """
        - **Fácil**: conceitos básicos de Python (sintaxe, tipos, operadores)  
        - **Médio**: estruturas de dados, métodos, list comprehensions  
        - **Difícil**: conceitos avançados (decorators, generators, context managers)
        """
    )

    st.markdown("### Quando estiver pronto, clique em **Começar o jogo** 👇")
    if st.button("🚀 Começar o jogo", use_container_width=True, type="primary"):
        set_page("jogo")

    with st.expander("ℹ️ Como jogar"):
        st.markdown(
            """
            - Leia a pergunta sobre Python exibida na tela  
            - Selecione a resposta correta entre as opções  
            - Clique em **Responder** para validar  
            - Veja a explicação da resposta correta  
            - Ao final, veja sua pontuação final!
            """
        )


def render_game():
    render_header()

    # Progresso
    current = min(st.session_state.question_number, st.session_state.total_questions)
    st.progress(current / st.session_state.total_questions)

    col_info1, col_info2 = st.columns(2)
    with col_info1:
        st.metric("Pergunta", f"{current}/{st.session_state.total_questions}")
    with col_info2:
        st.metric("Pontuação", st.session_state.score)

    if st.session_state.question_number > st.session_state.total_questions:
        render_results()
        return

    question = get_or_create_question()
    if not question:
        st.error("Erro ao carregar a pergunta.")
        return

    # Verificar se a pergunta já foi respondida
    is_answered = st.session_state.question_number in st.session_state.answered_questions
    
    if is_answered:
        # Mostrar feedback da resposta
        answer_data = st.session_state.answered_questions[st.session_state.question_number]
        st.markdown("---")
        st.markdown("### 📊 Resultado da sua resposta:")
        st.markdown(answer_data["feedback"])
        st.markdown("---")
    
    st.markdown("### Responda a pergunta abaixo:")
    st.markdown(
        f"""
        <div style="font-size: 1.5rem; font-weight: 600; margin: 1.5rem 0; padding: 1rem; background-color: #f0f2f6; border-radius: 10px; color: #1f78b4;">
            {question["question"]}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Criar opções de múltipla escolha
    # Se já respondeu, mostrar a resposta selecionada (desabilitada)
    if is_answered:
        answer_data = st.session_state.answered_questions[st.session_state.question_number]
        selected_option = answer_data["answer"]
        st.radio(
            "Sua resposta:",
            options=range(len(question["options"])),
            format_func=lambda i: f"{chr(65+i)}. {question['options'][i]}",
            index=selected_option,
            key=f"answer_radio_{st.session_state.question_number}",
            disabled=True,
        )
    else:
        selected_option = st.radio(
            "Selecione sua resposta:",
            options=range(len(question["options"])),
            format_func=lambda i: f"{chr(65+i)}. {question['options'][i]}",  # A, B, C, D
            key=f"answer_radio_{st.session_state.question_number}",
        )

    # Botões de ação
    if not is_answered:
        # Se ainda não respondeu, mostrar botões de resposta e navegação
        col_prev, col_respond, col_skip = st.columns([1, 2, 1])
        with col_prev:
            if st.button("⬅️ Pergunta anterior", use_container_width=True, disabled=st.session_state.question_number == 1):
                st.session_state.question_number -= 1
                st.rerun()
        with col_respond:
            if st.button("✅ Responder", type="primary", use_container_width=True):
                handle_answer(selected_option)
                st.rerun()
        with col_skip:
            if st.button("⏭ Pular pergunta", use_container_width=True):
                correct_option = question["options"][question["correct"]]
                feedback = (
                    f"⏭ Você pulou esta pergunta.\n\n"
                    f"✅ **Resposta correta:** {correct_option}\n\n"
                    f"💡 **Explicação:** {question['explanation']}"
                )
                st.session_state.answered_questions[st.session_state.question_number] = {
                    "answer": -1,
                    "correct": False,
                    "feedback": feedback
                }
                update_score()
                st.rerun()
    else:
        # Se já respondeu, mostrar botões de navegação
        col_prev, col_next, col_menu = st.columns([1, 1, 1])
        with col_prev:
            if st.button("⬅️ Pergunta anterior", use_container_width=True, disabled=st.session_state.question_number == 1):
                st.session_state.question_number -= 1
                st.rerun()
        with col_next:
            if st.session_state.question_number < st.session_state.total_questions:
                if st.button("➡️ Próxima pergunta", type="primary", use_container_width=True):
                    st.session_state.question_number += 1
                    st.rerun()
            else:
                if st.button("🏁 Ver resultados", type="primary", use_container_width=True):
                    st.session_state.question_number = st.session_state.total_questions + 1
                    st.rerun()
        with col_menu:
            if st.button("🏠 Menu", use_container_width=True):
                set_page("menu")

    st.markdown("---")
    if st.button("⬅️ Voltar ao menu", use_container_width=True):
        set_page("menu")


def render_results():
    st.markdown("## 🎉 Resultado final")
    total = st.session_state.total_questions
    score = st.session_state.score
    percentage = (score / total) * 100 if total else 0

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Pontuação", f"{score} / {total}")
    with col2:
        st.metric("Aproveitamento", f"{percentage:.0f}%")

    if percentage == 100:
        st.success("Incrível! Você acertou tudo! 🏆")
    elif percentage >= 70:
        st.success("Muito bom! Você foi muito bem, continue praticando! 💪")
    elif percentage >= 40:
        st.info("Bom esforço! Que tal tentar mais uma vez em outro nível? 🙂")
    else:
        st.warning("Não desanime! A prática leva à perfeição. Tente novamente! 💡")

    st.markdown("---")
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("🔁 Jogar novamente", use_container_width=True):
            reset_game()
    with col_btn2:
        if st.button("⬅️ Voltar ao menu inicial", use_container_width=True):
            set_page("menu")


def main():
    st.set_page_config(
        page_title="Python em questões",
        page_icon="🐍",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    init_session_state()

    # Sidebar simples com navegação
    with st.sidebar:
        st.title("Navegação")
        if st.button("🏠 Menu inicial", use_container_width=True):
            set_page("menu")
        if st.button("🎮 Jogar", use_container_width=True):
            set_page("jogo")
        st.markdown("---")
        st.caption("Desenvolvido com ❤️ em Streamlit.")

    if st.session_state.page == "menu":
        render_menu()
    elif st.session_state.page == "jogo":
        render_game()
    else:
        set_page("menu")
        render_menu()


if __name__ == "__main__":
    main()

