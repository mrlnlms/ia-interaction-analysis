#!/usr/bin/env python3
"""Finaliza o trabalho de provas:
- Gera 3 mds premium (Fundamentos+Python, Clustering I, Clustering II) com texto oficial USP + quote do chat
- Regenera 11 mds chat-based com notas oficiais
- Cria estrutura tests/attachments/ em cada pasta de aula
- Copia imagens + ajusta paths
- Move mds pros destinos corretos
"""
import json
import re
import shutil
from pathlib import Path

RAW = Path("/Users/mosx/Desktop/multi-ai-session-data-extractor/data/raw/Claude.ai")
CLASSES = Path("/Users/mosx/Desktop/Data Science & Analytics/classes")
ASSETS_SRC = RAW / "assets"
STAGING = Path.home() / "Desktop" / "provas"
STAGING_ASSETS = STAGING / "assets"

# -------------------- helpers --------------------

def msg_text(m):
    if m.get("text"):
        return m["text"]
    return "\n".join(c.get("text", "") for c in (m.get("content") or []) if c.get("type") == "text")


def load_conv(cid):
    return json.loads((RAW / "conversations" / f"{cid}.json").read_text())["chat_messages"]


def copy_asset(file_uuid, dest_attachments: Path) -> str | None:
    """Copia asset webp pra destino. Retorna filename (relativo ao md)."""
    candidates = list(ASSETS_SRC.glob(f"{file_uuid}*_preview.webp"))
    if not candidates:
        candidates = list(ASSETS_SRC.glob(f"{file_uuid}*.webp"))
    if not candidates:
        return None
    src = candidates[0]
    dest_attachments.mkdir(parents=True, exist_ok=True)
    dst = dest_attachments / src.name
    if not dst.exists():
        shutil.copy2(src, dst)
    return src.name


def indent_as_quote(text: str) -> str:
    if not text.strip():
        return ""
    return "\n".join(f"> {ln}" if ln.strip() else ">" for ln in text.strip().split("\n"))


def extract_claude_answer_and_rationale(reply: str) -> tuple[str, str]:
    """Retorna (resposta marcada pelo Claude, racional completo)."""
    if not reply:
        return ("", "")
    txt = reply.strip()
    body = re.sub(r"^#{1,4}\s*Quest[ãa]o\s*\d+\s*[—\-:]?\s*[^\n]*\n+", "", txt, count=1, flags=re.I).strip()

    matches = list(re.finditer(r"\*\*\s*resposta\s*:?\s*([^\*\n]{1,250}?)\s*\*\*", body, re.I))
    if matches:
        raw = matches[-1].group(1).strip().rstrip(".,;")
        ans = f"Alternativa {raw}" if raw.isdigit() else raw
        return (ans, body)

    matches = list(re.finditer(r"#{1,6}\s*resposta\s*:?\s*\*\*([^\*\n]+?)\*\*", body, re.I))
    if matches:
        return (matches[-1].group(1).strip().rstrip(".,;"), body)

    m = re.search(
        r"(?:a\s+)?(?:resposta\s+correta\s+é|correta\s+é|alternativa\s+correta\s+é|resposta\s+é|exceção\s+é|incorreta\s+é)\s*:?\s*\*\*([^\*\n]+?)\*\*",
        body, re.I,
    )
    if m:
        return (m.group(1).strip().rstrip(".,;"), body)

    m = re.search(r"resposta\s+correta\s*:?\s*([^\n]{3,250})", body, re.I)
    if m:
        ans = re.sub(r"^\*+|\*+$", "", m.group(1).strip().rstrip(".,;")).strip()
        return (ans[:200], body)

    for match in re.finditer(r"\*\*([^\*\n]{2,250}?)\*\*", body):
        cand = match.group(1).strip().rstrip(".,;")
        if re.search(r"^(quest[ãa]o\s*\d|análise|resposta|incorreta|correta|exceção)\s*$", cand, re.I):
            continue
        return (cand, body)

    for ln in body.split("\n"):
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            return (ln[:200], body)
    return ("", body)


# -------------------- 3 provas premium (texto oficial) --------------------

# Helper pra buscar um par (user_q, assistant_a) no chat por match textual
def find_chat_qa(msgs, needle: str, min_score: int = 30):
    """Acha user msg que contém 'needle' e retorna (user_text, assistant_text, user_idx)."""
    needle_norm = needle.lower().strip()[:60]
    for i, m in enumerate(msgs):
        if m["sender"] != "human":
            continue
        txt = msg_text(m)
        if needle_norm in txt.lower():
            # próxima assistant msg
            for j in range(i + 1, min(i + 5, len(msgs))):
                if msgs[j]["sender"] == "assistant":
                    return (txt, msg_text(msgs[j]), i)
            return (txt, "", i)
    return None


PREMIUM_PROVAS = [
    {
        "filename": "2025-11-19-fundamentos-python.md",
        "dest_pasta": None,  # raiz do CLASSES
        "nome": "Avaliação de Fundamentos de Estatística e Introdução à Programação com Python",
        "realizada": "19/11/2025",
        "nota": "10/10",
        "tentativa": "1 de 3",
        "chat_ref": {
            "conv_id": "889185f8-4051-4d02-bf2a-753ce81332fa",
            "titulo": "Entendendo data wrangling: conceitos e etapas",
        },
        "questoes": [
            {
                "n": 1,
                "enunciado": "Assinale a alternativa que apresenta corretamente a definição da mediana de uma variável.",
                "resposta": "É o elemento central da distribuição de uma variável que esteja com seus valores ordenados de forma crescente.",
                "chat_needle": "qual a definição simples da mediana",
            },
            {
                "n": 2,
                "enunciado": "Assinale a alternativa que apresenta uma estatística descritiva que pode ser corretamente aplicada a uma variável qualitativa.",
                "resposta": "Tabela de frequências.",
                "chat_needle": None,
            },
            {
                "n": 3,
                "enunciado": "Assinale a alternativa que preenche corretamente as lacunas a seguir.\n\n*\"A assimetria e a curtose são medidas de _____ e podem ser aplicadas às variáveis _____.\"*",
                "resposta": "forma; quantitativas.",
                "chat_needle": "assimetria e a curtose são medidas",
            },
            {
                "n": 4,
                "enunciado": "Assinale a alternativa que apresenta corretamente o resultado de executar o comando\n\n```python\nnumeros = pd.Series([1,2,3,4,5])\n```\n\nno Python.",
                "resposta": "Gera uma série do pandas contendo números.",
                "chat_needle": "numeros = pd.Series",
            },
            {
                "n": 5,
                "enunciado": "Para criar um gráfico com as frequências das categorias de variáveis qualitativas no pacote Seaborn do Python, utiliza-se a função:",
                "resposta": "countplot.",
                "chat_needle": None,
            },
            {
                "n": 6,
                "enunciado": "Dentre as alternativas a seguir, assinale aquela que apresenta uma função que tem o objetivo de excluir variáveis do banco de dados.",
                "resposta": "`.drop(columns=[ ])`",
                "chat_needle": "excluir variáveis do banco",
            },
            {
                "n": 7,
                "enunciado": "Com base em uma tabela de contingência entre duas variáveis categóricas, o valor da estatística qui-quadrado da tabela e seu p-valor são utilizados para:",
                "resposta": "Analisar se existe associação estatisticamente significativa entre as variáveis.",
                "chat_needle": "tabela de contingência entre duas variáveis",
            },
            {
                "n": 8,
                "enunciado": "Sobre o coeficiente de correlação de Pearson, assinale a alternativa __CORRETA__:",
                "resposta": "Seus valores podem variar entre os limites -1 e +1.",
                "chat_needle": "coeficiente de correlação de Pearson",
            },
            {
                "n": 9,
                "enunciado": "Assinale a alternativa que apresenta corretamente o objetivo de executar o comando\n\n```python\nimport pandas as pd\n```\n\nno Python.",
                "resposta": "Importar o pacote pandas e atribuir apelido pd.",
                "chat_needle": None,
            },
            {
                "n": 10,
                "enunciado": "Assinale a alternativa que apresenta corretamente o objetivo de executar o comando `pip install pandas` no Python.",
                "resposta": "Instalar o pacote pandas no python.",
                "chat_needle": None,
            },
        ],
    },
    {
        "filename": "2025-11-19-clustering-i.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/01 - Clustering/2025-11-11 Unsupervised Machine Learning Clustering I",
        "nome": "Avaliação de Unsupervised Machine Learning: Clustering I",
        "realizada": "19/11/2025 às 09h46",
        "nota": "10/10",
        "tentativa": "1 de 3",
        "chat_ref": {
            "conv_id": "889185f8-4051-4d02-bf2a-753ce81332fa",
            "titulo": "Entendendo data wrangling: conceitos e etapas",
        },
        "questoes": [
            {"n": 1, "enunciado": "No contexto da análise de clusters, assinale a alternativa que indica corretamente quando é necessário aplicar o procedimento inicial de ZScore nas variáveis.", "resposta": "Quando as variáveis apresentarem diferenças nas unidades de medidas.", "chat_needle": None},
            {"n": 2, "enunciado": "Sobre a escolha da medida de dissimilaridade para uma análise de cluster hierárquico aglomerativo, assinale a alternativa correta.", "resposta": "É relevante, pois medidas de dissimilaridade distintas podem gerar agrupamentos hierárquicos aglomerativos distintos.", "chat_needle": "medida de dissimilaridade para uma análise de cluster"},
            {"n": 3, "enunciado": "Sobre os métodos de encadeamento na análise de cluster, quando houver pelo menos um cluster formado, é correto afirmar que:", "resposta": "O single linkage privilegia as menores distâncias entre observações.", "chat_needle": "métodos de encadeamento na análise de cluster"},
            {"n": 4, "enunciado": "Assinale a alternativa INCORRETA sobre conceitos relativos à análise de clusters:", "resposta": "A análise de clusters tem como resultado a criação de modelos preditivos.", "chat_needle": None},
            {"n": 5, "enunciado": "Na análise hierárquica aglomerativa de clusters, assinale a alternativa correta sobre o método de encadeamento complete linkage quando houver pelo menos um cluster formado na análise.", "resposta": "Considera as distâncias entre as observações mais distantes.", "chat_needle": "complete linkage quando houver pelo menos um cluster formado"},
            {"n": 6, "enunciado": "Assinale a alternativa correta em relação ao objetivo geral em uma análise de clusters.", "resposta": "Criar grupos homogêneos internamente e heterogêneos entre si.", "chat_needle": "objetivo geral em uma análise de clusters"},
            {"n": 7, "enunciado": "Dentre os elementos listados a seguir, assinale a alternativa que contém os elementos diretamente relacionados à análise de cluster hierárquica aglomerativa.", "resposta": "Medidas de dissimilaridade; métodos de encadeamento.", "chat_needle": None},
            {"n": 8, "enunciado": "Na análise de cluster hierárquica aglomerativa, assinale a alternativa correta em relação ao uso do dendrograma.", "resposta": "É utilizado com a finalidade de visualizar graficamente a formação dos clusters.", "chat_needle": "uso do dendrograma"},
            {"n": 9, "enunciado": "Em um banco de dados com 100 observações a serem clusterizadas pelo método hierárquico aglomerativo, qual é o número de clusters existente ao final de todos os estágios de clusterização?", "resposta": "1.", "chat_needle": "100 observações a serem clusterizadas"},
            {"n": 10, "enunciado": "Assinale a alternativa que apresenta a principal característica do método de encadeamento average linkage quando houver pelo menos um cluster formado na análise.", "resposta": "Utiliza como referência a distância média entre as observações.", "chat_needle": None},
        ],
    },
    {
        "filename": "2025-12-11-clustering-ii.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/01 - Clustering/2025-11-18 Unsupervised Machine Learning Clustering II",
        "nome": "Avaliação de Unsupervised Machine Learning: Clustering II",
        "realizada": "11/12/2025 às 07h00",
        "nota": "10/10",
        "tentativa": "1 de 3",
        "chat_ref": {
            "conv_id": "2c8b8fee-cda8-452d-a9c5-5024302d1939",
            "titulo": "USP: Provas K-Means + PCA",
        },
        "questoes": [
            {"n": 1, "enunciado": "Assinale a alternativa correta em relação aos procedimentos de clusterização:", "resposta": "Após o K-means, o teste F calcula a variabilidade entre os grupos dividida pela variabilidade dentro dos grupos para cada variável para analisar quais contribuíram para a formação de pelo menos um grupo.", "chat_needle": "procedimentos de clusterização"},
            {"n": 2, "enunciado": "Ao analisar um dendrograma resultante de uma análise de cluster hierárquica aglomerativa, é correto afirmar que:", "resposta": "Ao traçar uma linha horizontal no gráfico, o número de vezes que a linha corta o dendrograma indica quantos clusters formam-se naquele nível.", "chat_needle": "analisar um dendrograma resultante"},
            {"n": 3, "enunciado": "Em relação ao método de Elbow para identificação da quantidade de clusters, assinale a afirmativa correta:", "resposta": "Apresenta um gráfico da soma dos quadrados totais internos aos clusters em função do número de clusters.", "chat_needle": "método de Elbow"},
            {"n": 4, "enunciado": "Assinale a alternativa que apresenta a principal característica do método de encadeamento \"average linkage\" para a realização de uma clusterização hierárquica aglomerativa:", "resposta": "Utiliza como referência a distância média entre as observações quando há pelo menos um cluster formado.", "chat_needle": "average linkage"},
            {"n": 5, "enunciado": "Sobre o método de clusterização não hierárquico K-means, assinale a alternativa correta:", "resposta": "Baseia-se na minimização da soma dos quadrados das distâncias das observações em relação aos centroides de seus respectivos clusters.", "chat_needle": "clusterização não hierárquico K-means"},
            {"n": 6, "enunciado": "Em relação ao dendrograma da análise de clusters, assinale a alternativa correta:", "resposta": "É importante analisar os dendrogramas formados por mais de um método de encadeamento, pois diferentes métodos de encadeamento podem apresentar dendrogramas distintos.", "chat_needle": "dendrograma da análise de clusters"},
            {"n": 7, "enunciado": "Assinale a alternativa que contém um elemento pertinente à análise de cluster com o Método Não Hierárquico k-means:", "resposta": "Centroides dos clusters.", "chat_needle": "Método Não Hierárquico"},
            {"n": 8, "enunciado": "Assinale a alternativa que apresenta a principal característica do método de encadeamento \"complete linkage\" para a realização de uma clusterização hierárquica aglomerativa:", "resposta": "Utiliza como referência a distância entre as observações mais distantes quando há pelo menos um cluster formado.", "chat_needle": "complete linkage"},
            {"n": 9, "enunciado": "Após a realização de uma análise de cluster, o teste F para análise de variâncias é utilizado fundamentalmente para:", "resposta": "Analisar quais variáveis contribuíram para a formação de pelo menos um cluster.", "chat_needle": "teste F para análise de variâncias"},
            {"n": 10, "enunciado": "Sobre a análise dos \"saltos\" de distâncias no dendrograma, é correto afirmar que:", "resposta": "Grandes saltos unem observações muito distintas.", "chat_needle": "saltos"},
        ],
    },
]


def render_premium(prova: dict) -> str:
    out = [f"# {prova['nome']}\n"]
    out.append(f"**Realizada:** {prova['realizada']} · **Nota:** {prova['nota']} · **Tentativa:** {prova['tentativa']}\n")
    cref = prova["chat_ref"]
    out.append(f"**Chat de apoio:** [{cref['titulo']}](https://claude.ai/chat/{cref['conv_id']})\n")
    out.append(f"**ID:** `{cref['conv_id']}`\n")
    out.append("\n---\n")

    msgs = load_conv(cref["conv_id"])
    for q in prova["questoes"]:
        out.append(f"## Questão {q['n']} · Pontuação 1.0\n")
        out.append(q["enunciado"])
        out.append("")
        out.append(f"**Resposta correta:** {q['resposta']}\n")
        if q["chat_needle"]:
            found = find_chat_qa(msgs, q["chat_needle"])
            if found and found[1]:
                _, claude_reply, _ = found
                out.append(f"> [!quote] Discussão no chat\n{indent_as_quote(claude_reply)}")
            else:
                out.append(f"*Chat não localizado com o padrão `{q['chat_needle']}`.*")
        else:
            out.append("*Não passou pelo chat — respondida direto na plataforma.*")
        out.append("\n---\n")
    return "\n".join(out)


# -------------------- 11 provas chat-based (regera com nota) --------------------

CHAT_PROVAS = [
    {
        "filename": "2025-12-11-pca-i.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/02 - Análise Fatorial e PCA/2025-11-25 Unsupervised Machine Learning Análise Fatorial e PCA I",
        "nome": "Avaliação de Unsupervised Machine Learning: Análise Fatorial e PCA I",
        "realizada": "11/12/2025", "nota": "10/10",
        "conv": "2c8b8fee-cda8-452d-a9c5-5024302d1939", "chat_title": "USP: Provas K-Means + PCA",
        "seq_start": 20, "seq_end": 39,
    },
    {
        "filename": "2025-12-11-pca-ii.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/02 - Análise Fatorial e PCA/2025-12-02 Unsupervised Machine Learning Análise Fatorial e PCA II",
        "nome": "Avaliação de Unsupervised Machine Learning: Análise Fatorial e PCA II",
        "realizada": "11/12/2025", "nota": "10/10",
        "conv": "2c8b8fee-cda8-452d-a9c5-5024302d1939", "chat_title": "USP: Provas K-Means + PCA",
        "seq_start": 40, "seq_end": 59,
    },
    {
        "filename": "2026-02-12-acm-ii.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/03 - Análise de Correspondência Simples e Múltipla/2026-01-20 Unsupervised Machine Learning Análise de Correspondência Simples e Múltipla II",
        "nome": "Avaliação de Unsupervised Machine Learning: Análise de Correspondência Simples e Múltipla II",
        "realizada": "12/02/2026", "nota": "10/10",
        "conv": "ee1df088-4376-442d-8f49-a5531a331c49", "chat_title": "Resolução de questões de estatística",
        "seq_start": 0, "seq_end": 21,
    },
    {
        "filename": "2026-02-12-regressao-i.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/01 - Análise de Regressão Simples e Múltipla/2026-02-03 Supervised Machine Learning Análise de Regressão Simples e Múltipla I",
        "nome": "Avaliação de Supervised Machine Learning: Análise de Regressão Simples e Múltipla I",
        "realizada": "12/02/2026", "nota": "10/10",
        "conv": "ee1df088-4376-442d-8f49-a5531a331c49", "chat_title": "Resolução de questões de estatística",
        "seq_start": 22, "seq_end": 43,
    },
    {
        "filename": "2026-02-19-exercicios-aplicados.md",
        "dest_pasta": "03 - Unsupervised Machine Learning - Wilson Tarantin Junior/04 - Exercícios Aplicados/2026-01-27 Unsupervised Machine Learning Exercícios Aplicados",
        "nome": "Avaliação de Unsupervised Machine Learning: Exercícios Aplicados",
        "realizada": "19/02/2026", "nota": "9/10",
        "conv": "9028427f-a09b-4aff-a175-70e185e7423d", "chat_title": "Avaliação de aprendizado não supervisionado",
        "seq_start": 0, "seq_end": 22,
    },
    {
        "filename": "2026-02-19-regressao-ii.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/01 - Análise de Regressão Simples e Múltipla/2026-02-10 Supervised Machine Learning Análise de Regressão Simples e Múltipla II",
        "nome": "Avaliação de Supervised Machine Learning: Análise de Regressão Simples e Múltipla II",
        "realizada": "19/02/2026", "nota": "9/10",
        "conv": "9028427f-a09b-4aff-a175-70e185e7423d", "chat_title": "Avaliação de aprendizado não supervisionado",
        "seq_start": 24, "seq_end": 47,
    },
    {
        "filename": "2026-03-19-regressao-iii.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/01 - Análise de Regressão Simples e Múltipla/2026-02-24 Supervised Machine Learning Análise de Regressão Simples e Múltipla III",
        "nome": "Avaliação de Supervised Machine Learning: Análise de Regressão Simples e Múltipla III",
        "realizada": "19/03/2026", "nota": "9/10",
        "conv": "be6055d3-f4d5-46a6-bcdc-ec674d1036ab", "chat_title": "Respostas de estatística",
        "seq_start": 0, "seq_end": 26,
    },
    {
        "filename": "2026-03-19-regressao-iv.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/01 - Análise de Regressão Simples e Múltipla/2026-03-03 Supervised Machine Learning Análise de Regressão Simples e Múltipla IV",
        "nome": "Avaliação de Supervised Machine Learning: Análise de Regressão Simples e Múltipla IV",
        "realizada": "19/03/2026", "nota": "9/10",
        "conv": "be6055d3-f4d5-46a6-bcdc-ec674d1036ab", "chat_title": "Respostas de estatística",
        "seq_start": 27, "seq_end": 52,
    },
    {
        "filename": "2026-03-19-logistica-binaria-i.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/02 - Modelos Logísticos Binários e Multinomiais/2026-03-10 Supervised Machine Learning Modelos Logísticos Binários e Multinomiais I",
        "nome": "Avaliação de Supervised Machine Learning: Modelos Logísticos Binários e Multinomiais I",
        "realizada": "19/03/2026", "nota": "10/10",
        "conv": "be6055d3-f4d5-46a6-bcdc-ec674d1036ab", "chat_title": "Respostas de estatística",
        "seq_start": 53, "seq_end": 74,
    },
    {
        "filename": "2026-04-15-contagem-i.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/03 - Modelos para Dados de Contagem/2026-03-24 Supervised Machine Learning Modelos para Dados de Contagem I",
        "nome": "Avaliação de Supervised Machine Learning: Modelos para Dados de Contagem I",
        "realizada": "15/04/2026", "nota": "10/10",
        "conv": "d6e83af7-4b0b-46a8-beee-a48ec217408a", "chat_title": "Prova de estatística",
        "seq_start": 2, "seq_end": 33,
    },
    {
        "filename": "2026-04-15-multinivel-i.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/04 - Modelagem Multinível/2026-04-07 Supervised Machine Learning Modelagem Multinível I",
        "nome": "Avaliação de Supervised Machine Learning: Modelagem Multinível I",
        "realizada": "15/04/2026", "nota": "9/10",
        "conv": "d6e83af7-4b0b-46a8-beee-a48ec217408a", "chat_title": "Prova de estatística",
        "seq_start": 35, "seq_end": 57,
    },
    {
        "filename": "2026-04-15-contagem-ii.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/03 - Modelos para Dados de Contagem/2026-03-31 Supervised Machine Learning Modelos para Dados de Contagem II",
        "nome": "Avaliação de Supervised Machine Learning: Modelos para Dados de Contagem II",
        "realizada": "15/04/2026", "nota": "9/10",
        "conv": "d6e83af7-4b0b-46a8-beee-a48ec217408a", "chat_title": "Prova de estatística",
        "seq_start": 59, "seq_end": 82,
    },
    {
        "filename": "2026-04-24-multinivel-ii.md",
        "dest_pasta": "04 - Supervised Machine Learning - Luiz Paulo Fávero/04 - Modelagem Multinível/2026-04-14 Supervised Machine Learning Modelagem Multinível II",
        "nome": "Avaliação de Supervised Machine Learning: Modelagem Multinível II",
        "realizada": "24/04/2026", "nota": "10/10",
        "conv": "2863e21f-ba6f-485a-85cf-d5e1a7818561", "chat_title": "Prova de machine learning multinível",
        "seq_start": 0, "seq_end": 25,
    },
    {
        "filename": "2026-05-11-big-data-i.md",
        "dest_pasta": "05 - Big Data/2026-04-24 Big Data e Deployment de Modelos I - Helder Prado Santos",
        "nome": "Avaliação de Big Data e Deployment de Modelos I",
        "realizada": "11/05/2026", "nota": "10/10",
        "conv": "7c80f65f-630f-4bab-8936-a8ed132473ca", "chat_title": "Prova de Big Data e Deployment de Modelos",
        "seq_start": 0, "seq_end": 23,
    },
    {
        "filename": "2026-05-11-big-data-ii.md",
        "dest_pasta": "05 - Big Data/2026-04-28 Big Data e Deployment de Modelos II - Helder Prado Santos",
        "nome": "Avaliação de Big Data e Deployment de Modelos II",
        "realizada": "11/05/2026", "nota": "10/10",
        "conv": "7c80f65f-630f-4bab-8936-a8ed132473ca", "chat_title": "Prova de Big Data e Deployment de Modelos",
        "seq_start": 24, "seq_end": 47,
    },
]


def _asks_explanation(txt: str) -> bool:
    tl = txt.lower()
    markers = ("por que", "por quê", "porque", "explica", "explic", "detalh", "motivo", "racional",
               "não entend", "nao entend", "como assim", "tem certeza", "por qual", "justific")
    return any(mk in tl for mk in markers)


def is_question(text: str) -> bool:
    if not text or not text.strip():
        return False
    t = text.strip()
    tl = t.lower()
    if tl.startswith("avaliação finalizada") or "resumo da tentativa" in tl[:200]:
        return False
    has_assinale = "assinale" in tl
    has_questao_n = bool(re.search(r"quest[ãa]o\s*\d", tl))
    if has_assinale or has_questao_n:
        return True
    if re.match(r"^(avaliação de|bora,? agora|agora supervised|pca aula|agora focado)", tl[:30]):
        return False
    setup = ("me ajud", "ajude a respond", "vamos fazer", "vou te mandar", "pode mandar",
             "pode começar", "pronto p", "beleza", "explica", "por que", "por quê", "próxima",
             "proxima", "manda a prox", "valeu", "obrigad")
    if len(t) < 250 and any(p in tl for p in setup):
        return False
    lines = [ln for ln in t.split("\n") if ln.strip()]
    if len(t) > 150 and len(lines) >= 4:
        return True
    if len(t) > 300 and len(lines) >= 3:
        return True
    return False


def files_of_msg(m, attachments_dest: Path) -> list[str]:
    out = []
    for f in m.get("files") or []:
        fuid = f.get("file_uuid") or f.get("uuid")
        if fuid:
            name = copy_asset(fuid, attachments_dest)
            if name:
                out.append(f"attachments/{name}")
    return out


def chunk_blocks(msgs, attachments_dest: Path):
    blocks = []
    current = None
    pending_images = []
    accept_next_reply = True

    for m in msgs:
        sender = m["sender"]
        txt = msg_text(m)
        imgs = files_of_msg(m, attachments_dest)

        if sender == "human":
            if is_question(txt):
                if current:
                    blocks.append(current)
                current = {"q": txt, "imgs": pending_images + imgs, "replies": []}
                pending_images = []
                accept_next_reply = True
            else:
                if imgs:
                    if current: current["imgs"].extend(imgs)
                    else: pending_images.extend(imgs)
                if current and txt.strip():
                    accept_next_reply = _asks_explanation(txt)
        elif sender == "assistant":
            if current and txt.strip() and accept_next_reply:
                current["replies"].append(txt.strip())
                accept_next_reply = False

    if current:
        blocks.append(current)
    return blocks


def render_chat_based(prova: dict, attachments_dest: Path) -> str:
    out = [f"# {prova['nome']}\n"]
    out.append(f"**Realizada:** {prova['realizada']} · **Nota:** {prova['nota']} · **Tentativa:** 1 de 3\n")
    out.append(f"**Chat de apoio:** [{prova['chat_title']}](https://claude.ai/chat/{prova['conv']})\n")
    out.append(f"**ID:** `{prova['conv']}`\n")
    nota_num = int(prova["nota"].split("/")[0])
    if nota_num < 10:
        erros = 10 - nota_num
        out.append(f"\n> [!warning] Nota {prova['nota']} — {erros} Q com resposta do Claude diferente do gabarito oficial\n> O md abaixo mostra a resposta que o Claude indicou no chat. Pra saber qual Q específica divergiu da prova USP, passar o texto oficial da plataforma (ainda não fornecido).")
    out.append("\n---\n")

    msgs = json.loads((RAW / "conversations" / f"{prova['conv']}.json").read_text())["chat_messages"]
    msgs = msgs[prova["seq_start"]: prova["seq_end"] + 1]
    blocks = chunk_blocks(msgs, attachments_dest)

    for i, qa in enumerate(blocks, start=1):
        out.append(f"## Questão {i} · Pontuação 1.0\n")
        for img in qa["imgs"]:
            out.append(f"![]({img})\n")
        enunciado = re.sub(r"^\s*Quest[ãa]o\s*\d+\s*\n+", "", qa["q"].strip(), count=1, flags=re.I)
        out.append(enunciado)
        out.append("")
        if qa["replies"]:
            first = qa["replies"][0]
            ans, rat = extract_claude_answer_and_rationale(first)
            if ans:
                out.append(f"**Resposta (marcada pelo Claude):** {ans}\n")
            parts = []
            if rat and rat.strip():
                parts.append(rat)
            if len(qa["replies"]) > 1:
                for r in qa["replies"][1:]:
                    parts.append(r)
            if parts:
                combined = "\n\n".join(parts).strip()
                lines = [ln for ln in combined.split("\n") if ln.strip()]
                if len(combined) > 120 or len(lines) > 2:
                    out.append(f"> [!quote] Discussão no chat\n{indent_as_quote(combined)}")
        out.append("\n---\n")
    return "\n".join(out)


# -------------------- main --------------------

def main():
    # 1) Gerar mds premium nos destinos finais
    premium_count = 0
    for prova in PREMIUM_PROVAS:
        if prova["dest_pasta"] is None:
            # raiz do CLASSES (Fundamentos+Python) — sem tests/, sem attachments (não tem imagens)
            dest_md = CLASSES / prova["filename"]
        else:
            tests_dir = CLASSES / prova["dest_pasta"] / "tests"
            tests_dir.mkdir(parents=True, exist_ok=True)
            dest_md = tests_dir / prova["filename"]
        md = render_premium(prova)
        dest_md.write_text(md)
        print(f"  [premium] {dest_md.relative_to(CLASSES)}")
        premium_count += 1

    # 2) Gerar mds chat-based nos destinos finais
    chat_count = 0
    total_imgs = 0
    for prova in CHAT_PROVAS:
        tests_dir = CLASSES / prova["dest_pasta"] / "tests"
        tests_dir.mkdir(parents=True, exist_ok=True)
        attachments_dest = tests_dir / "attachments"
        md = render_chat_based(prova, attachments_dest)
        dest_md = tests_dir / prova["filename"]
        dest_md.write_text(md)
        n_imgs = md.count("![](")
        total_imgs += n_imgs
        chat_count += 1
        # remove attachments se vazio
        if attachments_dest.exists() and not any(attachments_dest.iterdir()):
            attachments_dest.rmdir()
        print(f"  [chat]    {dest_md.relative_to(CLASSES)} ({n_imgs} imgs)")

    # 3) Limpar staging
    if STAGING.exists():
        shutil.rmtree(STAGING)
        print(f"\n  removido staging: {STAGING}")

    print(f"\n✓ {premium_count} premium + {chat_count} chat-based = {premium_count + chat_count} mds em {CLASSES}")
    print(f"  {total_imgs} imagens copiadas pra attachments/ de cada pasta tests/")


if __name__ == "__main__":
    main()
