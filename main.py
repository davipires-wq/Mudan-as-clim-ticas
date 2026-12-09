from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "minha-chave-do-quiz"

acertos = 0


perguntas = [
    {
        "enunciado": "Qual é o principal gás responsável pelo aumento do efeito estufa causado pelas atividades humanas?",
        "alternativas": {
            "A": "Oxigênio (O₂)",
            "B": "Dióxido de carbono (CO₂)",
            "C": "Nitrogênio (N₂)",
            "D": "Hidrogênio (H₂)"
        },
        "resposta": "B",
        "explicacao": "O CO₂ é um dos principais gases responsáveis pelo aquecimento global causado pelas atividades humanas."
    },
    {
        "enunciado": "Qual atividade humana contribui para o aumento da concentração de CO₂ na atmosfera?",
        "alternativas": {
            "A": "Reflorestamento",
            "B": "Uso de energia solar",
            "C": "Queima de combustíveis fósseis",
            "D": "Preservação das florestas"
        },
        "resposta": "C",
        "explicacao": "A queima de combustíveis fósseis, como carvão, petróleo e gás natural, libera grandes quantidades de CO₂."
    },
    {
        "enunciado": "O que é o efeito estufa?",
        "alternativas": {
            "A": "Um fenômeno natural que retém parte do calor na atmosfera",
            "B": "Um fenômeno que impede totalmente a entrada da luz solar",
            "C": "O resfriamento da superfície terrestre",
            "D": "A destruição da camada de ozônio"
        },
        "resposta": "A",
        "explicacao": "O efeito estufa é um fenômeno natural essencial para manter a temperatura da Terra adequada à vida. Seu aumento intensifica o aquecimento global."
    },
    {
        "enunciado": "Qual das fontes de energia abaixo é considerada renovável?",
        "alternativas": {
            "A": "Carvão mineral",
            "B": "Petróleo",
            "C": "Gás natural",
            "D": "Energia eólica"
        },
        "resposta": "D",
        "explicacao": "A energia eólica utiliza a força dos ventos para gerar eletricidade, sem depender da queima de combustíveis fósseis."
    },
    {
        "enunciado": "Qual é uma das principais consequências do derretimento das geleiras continentais?",
        "alternativas": {
            "A": "Diminuição do nível dos oceanos",
            "B": "Elevação do nível do mar",
            "C": "Redução da temperatura global",
            "D": "Aumento da quantidade de água potável disponível"
        },
        "resposta": "B",
        "explicacao": "O derretimento de geleiras continentais adiciona água aos oceanos, contribuindo para a elevação do nível do mar."
    },
    {
        "enunciado": "Como o desmatamento contribui para as mudanças climáticas?",
        "alternativas": {
            "A": "Aumenta a absorção de CO₂ pelas florestas",
            "B": "Diminui a temperatura do planeta",
            "C": "Reduz a capacidade de absorção de CO₂ e pode liberar carbono armazenado",
            "D": "Elimina todos os gases de efeito estufa"
        },
        "resposta": "C",
        "explicacao": "As árvores absorvem CO₂ durante a fotossíntese. Quando as florestas são destruídas, essa capacidade diminui e o carbono armazenado pode ser liberado."
    },
    {
        "enunciado": "Qual gás de efeito estufa é liberado em grandes quantidades pela pecuária, especialmente pela digestão de ruminantes?",
        "alternativas": {
            "A": "Metano (CH₄)",
            "B": "Oxigênio (O₂)",
            "C": "Hidrogênio (H₂)",
            "D": "Hélio (He)"
        },
        "resposta": "A",
        "explicacao": "A digestão de animais ruminantes, como bovinos, libera metano, um gás de efeito estufa bastante potente."
    },
    {
        "enunciado": "O que significa o termo 'pegada de carbono'?",
        "alternativas": {
            "A": "A quantidade de oxigênio produzida por uma pessoa",
            "B": "A área de uma floresta preservada",
            "C": "A quantidade de água consumida em uma residência",
            "D": "A quantidade de gases de efeito estufa associada a uma atividade, pessoa ou produto"
        },
        "resposta": "D",
        "explicacao": "A pegada de carbono representa as emissões de gases de efeito estufa associadas a atividades, produtos, organizações ou indivíduos."
    },
    {
        "enunciado": "Qual é o principal objetivo do Acordo de Paris, firmado em 2015?",
        "alternativas": {
            "A": "Proibir toda atividade industrial no mundo",
            "B": "Limitar o aumento da temperatura média global e fortalecer ações climáticas",
            "C": "Acabar imediatamente com o uso de todos os veículos",
            "D": "Substituir todas as fontes de energia por energia nuclear"
        },
        "resposta": "B",
        "explicacao": "O Acordo de Paris busca manter o aquecimento global bem abaixo de 2 °C e perseguir esforços para limitá-lo a 1,5 °C em relação aos níveis pré-industriais."
    },
    {
        "enunciado": "O que é adaptação às mudanças climáticas?",
        "alternativas": {
            "A": "Aumentar a emissão de gases de efeito estufa",
            "B": "Impedir qualquer alteração no clima",
            "C": "Ajustar sociedades e ecossistemas para reduzir os danos causados pelos impactos climáticos",
            "D": "Abandonar todas as áreas urbanas"
        },
        "resposta": "C",
        "explicacao": "A adaptação envolve medidas como melhorar sistemas de drenagem, preparar cidades para ondas de calor e desenvolver práticas agrícolas resistentes à seca."
    }
]


@app.route('/')
def inicio():
    session.pop("indice_pergunta", None)
    return render_template('index.html')


@app.route("/quiz")
def quiz():
    if "indice_pergunta" not in session:
        session["indice_pergunta"] = 0
        session["acertos"] = 0

    indice = session["indice_pergunta"]

    return render_template(
        "quiz.html",
        pergunta=perguntas[indice],
        numero=indice + 1,
        acertos=acertos
    )


@app.route("/proxima", methods=["POST"])
def proxima():
    session["indice_pergunta"] += 1

    if session["indice_pergunta"] < len(perguntas):
        return redirect("/quiz")
    else:
        return redirect("/fim")


@app.route('/responder', methods=['POST'])
def responder():
    resposta = request.form.get("resposta")

    indice = session["indice_pergunta"]
    pergunta = perguntas[indice]

    if resposta == pergunta["resposta"]:
        session['acertos'] += 1
        return redirect('/correto')
    else:
        return redirect('/incorreto')


@app.route('/correto')
def correto():
    indice = session['indice_pergunta']
    pergunta = perguntas[indice]
    
    return render_template("correto.html", explicacao=pergunta["explicacao"])


@app.route('/incorreto')
def incorreto():
    indice = session['indice_pergunta']
    pergunta = perguntas[indice]
    
    return render_template("incorreto.html", explicacao=pergunta["explicacao"], pergunta=pergunta)


@app.route("/fim")
def fim():
    acertos = session["acertos"]

    session.pop("indice_pergunta", None)
    session.pop("acertos", None)

    return render_template("resultado.html", acertos=acertos)


if __name__ == "__main__":
    app.run(debug=True)
