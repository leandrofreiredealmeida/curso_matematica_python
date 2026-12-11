"""Funções de desenho do Módulo 07 — Geometria Analítica Plana e Espacial.

Propósito
---------
Este arquivo reúne as funções que desenham o plano cartesiano, pontos, segmentos e
polígonos nos notebooks do módulo 07. Assim os notebooks ficam curtos e todas as
figuras ficam com a mesma cara (a mesma do `utils_3d.py` do módulo 06).

Aos poucos, ele também guarda as **ferramentas que você já deduziu** (distância, ponto
médio etc.), para que os notebooks seguintes possam usá-las sem reescrevê-las.

Você não precisa entender este arquivo para estudar a matemática. Mas, se gosta de
programar, fique à vontade para ler, testar e modificar: o código foi escrito para
ser lido por quem está começando.

Como usar
---------
    import utils_ga as uga

    fig = uga.criar_plano_cartesiano(titulo="Meu primeiro desenho")
    fig = uga.desenhar_ponto(fig, (3, 2), rotulo="A", mostrar_coordenadas=True)
    fig = uga.desenhar_segmento(fig, (3, 2), (-1, -2))
    uga.mostrar(fig)

Toda função `desenhar_...` recebe a figura, acrescenta algo a ela e devolve a mesma
figura. Por isso escrevemos sempre `fig = uga.desenhar_...(fig, ...)`.

A regra das caixas abertas
--------------------------
Neste módulo, quem faz as contas é você. O arquivo tem duas partes:

1. **Desenho**: funções que só desenham. Podem ser usadas em qualquer notebook.
2. **Ferramentas já estudadas**: funções que calculam conteúdo do módulo
   (`distancia`, `ponto_medio` etc.). Uma função só entra aqui DEPOIS de ter sido
   deduzida e programada por você num notebook, e só é usada pelo `uga` a partir do
   notebook SEGUINTE. A docstring de cada uma diz onde ela foi deduzida.

Se um desenho precisar de uma conta que você ainda não estudou (por exemplo, os
pontos de uma circunferência), a conta fica escondida numa função interna (com
sublinhado no começo do nome) e o notebook avisa quando ela será estudada.

Histórico de versões
--------------------
v1 — notebook 01: núcleo de desenho 2D (plano cartesiano, ponto, pontos, segmento,
     polígono, projeções, triângulo das diferenças, rótulo, círculo de alcance);
     ferramentas distancia, ponto_medio, ponto_do_segmento, baricentro
v2 — notebook 02: desenhar_seta, desenhar_sentido_de_percurso,
     desenhar_reta_por_dois_pontos, criar_grafico; parâmetros rotulo_x, rotulo_y e
     passo em criar_plano_cartesiano; ferramentas area_orientada, area_triangulo,
     orientacao, estao_alinhados, area_poligono
v3 — notebook 03: desenhar_vetor, desenhar_angulo, desenhar_angulo_reto,
     desenhar_paralelogramo_dos_vetores; ferramentas vetor, modulo, versor,
     produto_escalar, angulo_entre, projecao, perpendicular, determinante_vetores
v4 — notebook 04: texto_equacao_geral, texto_equacao_reduzida, texto_equacao_vertical;
     desenhar_reta_da_equacao; ferramentas reta_por_dois_pontos,
     reta_por_ponto_e_normal, reta_por_ponto_e_diretor, reta_por_ponto_e_inclinacao,
     pertence_a_reta, coeficiente_angular, forma_reduzida, inclinacao, vetor_normal,
     vetor_diretor, intersecoes_com_eixos, mesma_reta, ponto_da_reta
v5 — notebook 05: mediatriz (atrasada do notebook 04); ferramentas posicao_relativa,
     sao_perpendiculares, intersecao_retas, angulo_entre_retas,
     reta_paralela_por_ponto, reta_perpendicular_por_ponto, tres_retas_concorrentes
v6 — notebook 06: desenhar_distancia; ferramentas valor_na_reta, distancia_orientada,
     distancia_ponto_reta, pe_da_perpendicular, simetrico_em_relacao_a_reta,
     distancia_entre_paralelas, bissetrizes, bissetriz_interna, incentro,
     raio_inscrito
v7 — notebook 07: desenhar_mascara, desenhar_fronteira; ferramentas satisfaz,
     satisfaz_todas, ordenar_anti_horario, vertices_da_regiao, regiao_limitada,
     otimizar_linear
v8 — notebook 08: desenhar_circunferencia, texto_equacao_circunferencia_reduzida,
     texto_equacao_circunferencia_geral; desenhar_circulo_de_alcance passa a usar
     desenhar_circunferencia; ferramentas circunferencia_para_geral,
     circunferencia_da_geral, classificar_equacao_circunferencia,
     pertence_a_circunferencia, circunferencia_por_diametro,
     circunferencia_por_tres_pontos, ponto_da_circunferencia
v9 — notebook 09: ferramentas potencia_do_ponto, posicao_ponto_circunferencia,
     posicao_reta_circunferencia, intersecao_reta_circunferencia, tangente_no_ponto,
     tangentes_por_ponto, tangentes_com_direcao, posicao_duas_circunferencias,
     eixo_radical, intersecao_circunferencias
v10 — notebook 10: desenhar_poligonal; ferramentas classificar_secao_conica,
     excentricidade_da_secao, esferas_de_dandelin
v11 — notebook 11: desenhar_elipse, texto_equacao_elipse; ferramentas
     elementos_da_elipse, elipse_por_focos, valor_na_elipse, posicao_ponto_elipse,
     ponto_da_elipse, tangente_a_elipse, area_elipse
v12 — notebook 12: desenhar_hiperbole, texto_equacao_hiperbole; ferramentas
     elementos_da_hiperbole, hiperbole_por_focos, valor_na_hiperbole,
     posicao_ponto_hiperbole, assintotas, tangente_a_hiperbole
v13 — notebook 13: desenhar_parabola, texto_equacao_parabola; ferramentas
     elementos_da_parabola, parabola_por_foco_e_diretriz,
     parabola_da_funcao_quadratica, posicao_ponto_parabola, tangente_a_parabola
v14 — notebook 14: desenhar_conica_geral, texto_equacao_conica_geral,
     desenhar_eixos_girados; ferramentas para_eixos_novos, para_eixos_originais,
     transladar_equacao, rotacionar_equacao, angulo_que_elimina_xy,
     discriminante_conica, classificar_conica, reduzir_conica,
     conica_por_foco_diretriz, coeficientes_da_conica
"""

# ==================================================================================
# Importações
# ==================================================================================
from __future__ import annotations

import math
from collections.abc import Sequence
from typing import TypeAlias

import numpy as np
import plotly.graph_objects as go

# Um ponto pode ser escrito como tupla, lista ou array do NumPy: (x, y) no plano e,
# a partir da parte espacial do módulo, (x, y, z).
Ponto: TypeAlias = Sequence[float] | np.ndarray

# Uma reta do plano é guardada como a tupla (a, b, c) da equação geral
# ax + by + c = 0 (notebook 04). Tuplas proporcionais são a MESMA reta.
Reta: TypeAlias = Sequence[float]

# Uma inequação do 1º grau em duas variáveis é guardada como a tupla
# (a, b, c, sinal), que significa "ax + by + c sinal 0" (notebook 07). O sinal é uma
# das strings "<", "<=", ">" ou ">=". Por exemplo, x + 2y ≤ 16 é (1, 2, -16, "<=").
# Um sistema de inequações é uma lista dessas tuplas.
Inequacao: TypeAlias = tuple[float, float, float, str]
_SINAIS = ("<", "<=", ">", ">=")

# Uma circunferência é guardada como a tupla (centro, raio), por exemplo ((2, -1), 3)
# (notebook 08). Os coeficientes da equação geral x² + y² + Dx + Ey + F = 0 são a
# tupla (D, E, F).
Circunferencia: TypeAlias = tuple[Ponto, float]

# Uma elipse de eixos paralelos aos eixos coordenados é guardada como a tupla
# (centro, a, b, eixo) (notebook 11): a é o semieixo MAIOR, b o semieixo menor
# (a >= b > 0) e eixo diz onde está o eixo maior: "x" (horizontal) ou "y" (vertical).
# Por exemplo, x²/25 + y²/9 = 1 é ((0, 0), 5, 3, "x").
Elipse: TypeAlias = tuple[Ponto, float, float, str]

# Uma hipérbole de eixos paralelos aos eixos coordenados é guardada como a tupla
# (centro, a, b, eixo) (notebook 12): a é o semieixo REAL (metade da distância entre os
# vértices), b o semieixo imaginário, e eixo diz onde está o eixo real (o dos focos):
# "x" (horizontal) ou "y" (vertical). Aqui NÃO é exigido a >= b. Por exemplo,
# x²/16 − y²/9 = 1 é ((0, 0), 4, 3, "x") e y²/9 − x²/16 = 1 é ((0, 0), 3, 4, "y").
Hiperbole: TypeAlias = tuple[Ponto, float, float, str]

# Uma parábola de eixo paralelo a um dos eixos coordenados é guardada como a tupla
# (vertice, p, abertura) (notebook 13): p > 0 é o PARÂMETRO (a distância do foco à
# diretriz) e abertura diz para onde a curva abre: "cima", "baixo", "direita" ou
# "esquerda". Por exemplo, x² = 8y é ((0, 0), 4, "cima").
Parabola: TypeAlias = tuple[Ponto, float, str]
_ABERTURAS = ("cima", "baixo", "direita", "esquerda")

# A equação geral do 2º grau, Ax² + Bxy + Cy² + Dx + Ey + F = 0, é guardada como a
# tupla de coeficientes (A, B, C, D, E, F), nesta ordem (notebook 14). Uma
# circunferência, elipse, hipérbole ou parábola de qualquer posição (inclusive girada)
# pode ser escrita assim. Por exemplo, xy = 1 é (0, 1, 0, 0, 0, -1).
Conica: TypeAlias = Sequence[float]

# O sinal de menos dos textos de equações: o "−" tipográfico, mais longo que o "-".
_MENOS = "−"

# Tolerância numérica: o computador faz contas com pequenos erros de arredondamento,
# então "zero" na prática quer dizer "menor que este número".
TOLERANCIA = 1e-9


# ==================================================================================
# Cores (paleta Nord, tema escuro)
# ==================================================================================
# NORD e as chaves antigas de CORES são idênticas às do utils_3d.py (módulo 06):
# assim as figuras dos dois módulos têm a mesma identidade visual.
NORD = {
    "nord0": "#2E3440", "nord1": "#3B4252", "nord2": "#434C5E", "nord3": "#4C566A",
    "nord4": "#D8DEE9", "nord5": "#E5E9F0", "nord6": "#ECEFF4",
    "nord7": "#8FBCBB", "nord8": "#88C0D0", "nord9": "#81A1C1", "nord10": "#5E81AC",
    "nord11": "#BF616A", "nord12": "#D08770", "nord13": "#EBCB8B",
    "nord14": "#A3BE8C", "nord15": "#B48EAD",
}

# Cores por papel: assim o "elemento em destaque" tem a mesma cor em todos os
# notebooks. O fundo é escuro (padrão do curso), por isso textos, pontos e linhas de
# apoio usam os tons claros da paleta.
CORES = {
    # --- Chaves do utils_3d.py (mesmos valores) ---
    "fundo": NORD["nord0"],
    "texto": NORD["nord6"],
    "apoio": NORD["nord4"],
    "ponto": NORD["nord6"],
    "destaque": NORD["nord11"],
    "reta": NORD["nord10"],
    "reta_secundaria": NORD["nord12"],
    "plano": NORD["nord8"],
    "plano_secundario": NORD["nord14"],
    "plano_terciario": NORD["nord15"],
    "solido": NORD["nord9"],
    # --- Chaves novas do módulo 07 ---
    # Eixos e grade usam tons claros com transparência (veja criar_plano_cartesiano):
    # o eixo um pouco mais forte, a grade bem suave, para não competir com os dados.
    "eixo": NORD["nord4"],
    "grade": NORD["nord4"],
    "projecao": NORD["nord4"],   # linhas tracejadas de um ponto até os eixos
    "cateto_x": NORD["nord12"],  # o "quanto andou na horizontal", Δx
    "cateto_y": NORD["nord14"],  # o "quanto andou na vertical", Δy
    "alcance": NORD["nord13"],   # regiões de alcance (o círculo de visão do gancho)
}

# Transparências usadas no plano cartesiano (0 = invisível, 1 = cor cheia).
_OPACIDADE_EIXO = 0.6
_OPACIDADE_GRADE = 0.15
_OPACIDADE_PROJECAO = 0.7


# ==================================================================================
# Funções auxiliares internas
# ==================================================================================
def _como_coordenadas(ponto: Ponto) -> np.ndarray:
    """Transforma um ponto (tupla, lista ou array) num array de números decimais."""
    return np.asarray(ponto, dtype=float)


def _como_ponto_2d(ponto: Ponto) -> np.ndarray:
    """Como _como_coordenadas, mas confere que o ponto tem exatamente 2 coordenadas."""
    coordenadas = _como_coordenadas(ponto)
    if coordenadas.shape != (2,):
        raise ValueError(
            f"Um ponto do plano precisa ter 2 coordenadas, (x, y), mas recebi {ponto!r}."
        )
    return coordenadas


def _conferir_mesma_dimensao(a: np.ndarray, b: np.ndarray) -> None:
    """Confere que dois pontos têm a mesma quantidade de coordenadas (2 ou 3)."""
    if a.shape != b.shape or a.ndim != 1 or len(a) not in (2, 3):
        raise ValueError(
            "Os pontos precisam ter a mesma quantidade de coordenadas: "
            "2 no plano, (x, y), ou 3 no espaço, (x, y, z)."
        )


def _como_vetor(vetor: Ponto) -> np.ndarray:
    """Transforma um vetor (tupla, lista ou array) num array de 2 ou 3 números."""
    coordenadas = _como_coordenadas(vetor)
    if coordenadas.ndim != 1 or len(coordenadas) not in (2, 3):
        raise ValueError(
            "Um vetor precisa ter 2 coordenadas, (x, y), no plano, ou 3, (x, y, z), "
            f"no espaço, mas recebi {vetor!r}."
        )
    return coordenadas


def _eh_nulo(vetor: np.ndarray) -> bool:
    """Diz se todas as coordenadas do vetor são (praticamente) zero."""
    return bool(np.all(np.abs(vetor) < TOLERANCIA))


def _angulo_da_direcao(vetor: Ponto) -> float:
    """Devolve o ângulo (em radianos, entre −π e π) que a direção do vetor forma com
    o semieixo x positivo, medido no sentido anti-horário.

    Usa math.atan2(y, x), que recebe as duas coordenadas separadas e por isso acerta
    o quadrante (math.atan(y / x) não conseguiria distinguir (1, 1) de (−1, −1)).
    Esta conta é estudada no notebook 03.
    """
    x, y = _como_ponto_2d(vetor)
    return math.atan2(y, x)


def _cor_transparente(cor: str, opacidade: float) -> str:
    """Converte uma cor como "#D8DEE9" no formato "rgba(216, 222, 233, 0.2)".

    Os dois primeiros dígitos depois do # são o vermelho, os dois seguintes o verde e
    os dois últimos o azul, escritos na base 16.
    """
    vermelho, verde, azul = (int(cor[i : i + 2], 16) for i in (1, 3, 5))
    return f"rgba({vermelho}, {verde}, {azul}, {opacidade})"


def _formatar_numero(valor: float) -> str:
    """Escreve um número do jeito do texto do curso: 2, -1, 1,5 ou 3,33.

    Inteiros aparecem sem casas decimais (2, e não 2.0); os demais, com no máximo 2
    casas e vírgula decimal.
    """
    arredondado = round(float(valor), 2)
    if abs(arredondado - round(arredondado)) < TOLERANCIA:
        # round() sem casas decimais devolve um inteiro; isso também transforma um
        # "-0.0" em 0.
        return str(round(arredondado))
    # "1.50" -> "1.5" -> "1,5": tiramos os zeros do fim e trocamos o ponto pela vírgula.
    texto = f"{arredondado:.2f}".rstrip("0")
    return texto.replace(".", ",")


def _formatar_valor_absoluto(valor: float, casas: int) -> str:
    """Escreve o valor absoluto de um número com até `casas` casas e vírgula decimal.

    Inteiros aparecem sem casas decimais (3, e não 3.0); os demais, com no máximo
    `casas` casas, sem zeros sobrando no fim: 0,5 e não 0,50. O sinal fica de fora,
    porque nas equações ele vira o " + " ou o " − " entre os termos.
    """
    arredondado = round(abs(float(valor)), casas)
    if abs(arredondado - round(arredondado)) < TOLERANCIA:
        return str(round(arredondado))
    texto = f"{arredondado:.{casas}f}".rstrip("0")
    return texto.replace(".", ",")


def _juntar_termos(termos: list[tuple[float, str]], casas: int) -> str:
    """Monta uma soma "limpa" a partir de pares (coeficiente, variável).

    Exemplo: [(3, "x"), (-4, "y"), (10, "")] vira "3x − 4y + 10".
    Regras: termos com coeficiente zero (depois de arredondar) somem; coeficiente 1
    não é escrito ("x", e não "1x"); o sinal de cada termo vira " + " ou " − " entre
    os termos, e só o primeiro termo pode começar com "−". Se todos os termos
    sumirem, a soma é "0".
    """
    partes = []
    for coeficiente, variavel in termos:
        numero = _formatar_valor_absoluto(coeficiente, casas)
        if numero == "0":
            continue   # termo zero: não aparece na equação
        if numero == "1" and variavel:
            numero = ""   # "1x" vira só "x"
        negativo = coeficiente < 0
        if not partes:
            partes.append(f"{_MENOS if negativo else ''}{numero}{variavel}")
        else:
            partes.append(f" {_MENOS if negativo else '+'} {numero}{variavel}")
    return "".join(partes) if partes else "0"


def _como_reta(reta: Reta) -> tuple[float, float, float]:
    """Confere que a reta é uma tupla (a, b, c) válida e devolve os três números.

    Uma equação ax + by + c = 0 só representa uma reta quando a e b não são os dois
    zero.
    """
    try:
        a, b, c = (float(numero) for numero in reta)
    except (TypeError, ValueError):
        raise ValueError(
            "Uma reta é guardada como a tupla (a, b, c) da equação geral "
            f"ax + by + c = 0, mas recebi {reta!r}."
        ) from None
    if abs(a) < TOLERANCIA and abs(b) < TOLERANCIA:
        raise ValueError("Com a = 0 e b = 0, a equação não representa uma reta.")
    return a, b, c


def _como_inequacao(inequacao: Inequacao) -> tuple[float, float, float, str]:
    """Confere que a inequação é uma tupla (a, b, c, sinal) válida e devolve as partes.

    Aqui a = b = 0 é aceito: "0x + 0y + c sinal 0" não tem reta de fronteira, mas
    ainda é uma inequação (sempre verdadeira ou sempre falsa, conforme o c).
    """
    try:
        a, b, c, sinal = inequacao
        a, b, c = float(a), float(b), float(c)
    except (TypeError, ValueError):
        raise ValueError(
            "Uma inequação é guardada como a tupla (a, b, c, sinal), que significa "
            f"ax + by + c sinal 0, mas recebi {inequacao!r}."
        ) from None
    if sinal not in _SINAIS:
        raise ValueError(
            f'O sinal da inequação precisa ser "<", "<=", ">" ou ">=", mas recebi {sinal!r}.'
        )
    return a, b, c, sinal


def _tem_fronteira(inequacao: Inequacao) -> bool:
    """Diz se a inequação tem uma reta de fronteira (a e b não são os dois zero)."""
    a, b, _, _ = _como_inequacao(inequacao)
    return abs(a) >= TOLERANCIA or abs(b) >= TOLERANCIA


def _formatar_ponto(rotulo: str | None, ponto: Ponto) -> str:
    """Monta o texto de um ponto: "A(2, 3)" ou, com decimais, "M(1,5; 2)".

    Quando alguma coordenada tem vírgula decimal, as coordenadas são separadas por
    ponto e vírgula, para não confundir "1,5" com duas coordenadas.
    """
    textos = [_formatar_numero(c) for c in _como_coordenadas(ponto)]
    separador = "; " if any("," in texto for texto in textos) else ", "
    return f"{rotulo or ''}({separador.join(textos)})"


def _posicao_do_texto(direcao_x: float, direcao_y: float) -> str:
    """Escolhe o "textposition" do Plotly que empurra um texto na direção dada.

    Exemplo: direção (1, 1), para cima e para a direita, dá "top right".
    """
    vertical = "top" if direcao_y >= 0 else "bottom"
    if abs(direcao_x) < 0.3 * abs(direcao_y):
        horizontal = "center"   # direção quase vertical: texto centralizado
    elif direcao_x > 0:
        horizontal = "right"
    else:
        horizontal = "left"
    return f"{vertical} {horizontal}"


def _escrever(
    fig: go.Figure,
    posicao: Ponto,
    texto: str,
    cor: str,
    tamanho: float,
    posicao_do_texto: str = "middle center",
) -> go.Figure:
    """Escreve um texto no plano, sem marcador e sem informação ao passar o mouse."""
    x, y = _como_ponto_2d(posicao)
    fig.add_trace(
        go.Scatter(
            x=[x], y=[y],
            mode="text",
            text=[texto],
            textposition=posicao_do_texto,
            textfont=dict(color=cor, size=tamanho),
            cliponaxis=False,
            hoverinfo="skip",
            showlegend=False,
        )
    )
    return fig


def _pontos_da_circunferencia(
    centro: Ponto, raio: float, quantidade: int = 120
) -> tuple[np.ndarray, np.ndarray]:
    """Devolve os x e os y de `quantidade` pontos igualmente espaçados numa
    circunferência (o último repete o primeiro, para a linha se fechar).

    A conta usa seno e cosseno, como no ciclo trigonométrico (módulo 05): o ponto do
    ângulo t é (cx + r·cos t, cy + r·sen t). São as equações paramétricas da
    circunferência, estudadas no notebook 08.
    """
    cx, cy = _como_ponto_2d(centro)
    t = np.linspace(0, 2 * np.pi, quantidade + 1)
    return cx + raio * np.cos(t), cy + raio * np.sin(t)


def _como_elipse(elipse: Elipse) -> tuple[np.ndarray, float, float, str]:
    """Confere que a elipse é uma tupla (centro, a, b, eixo) válida e devolve as partes.

    Regras (notebook 11): a e b positivos, a >= b (a é sempre o semieixo MAIOR) e
    eixo igual a "x" (eixo maior horizontal) ou "y" (eixo maior vertical).
    """
    try:
        centro, a, b, eixo = elipse
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        raise ValueError(
            "Uma elipse é guardada como a tupla (centro, a, b, eixo), por exemplo "
            f'((0, 0), 5, 3, "x"), mas recebi {elipse!r}.'
        ) from None
    if eixo not in ("x", "y"):
        raise ValueError(
            'O eixo da elipse precisa ser "x" (eixo maior horizontal) ou "y" (eixo '
            f"maior vertical), mas recebi {eixo!r}."
        )
    if a <= 0 or b <= 0:
        raise ValueError("Os semieixos a e b de uma elipse precisam ser positivos.")
    if a < b - TOLERANCIA:
        raise ValueError(
            f"Na tupla (centro, a, b, eixo), a é o semieixo MAIOR, mas recebi a = "
            f"{_formatar_numero(a)} e b = {_formatar_numero(b)}. Troque os dois e "
            "escolha o eixo do lado maior (\"x\" ou \"y\")."
        )
    return _como_ponto_2d(centro), a, b, eixo


def _semieixos_na_horizontal_e_na_vertical(elipse: Elipse) -> tuple[float, float]:
    """Devolve (semieixo horizontal, semieixo vertical) da elipse.

    Com o eixo maior horizontal ("x"), são (a, b); com o eixo maior vertical ("y"),
    são (b, a). Os quadrados desses números são os denominadores da equação reduzida.
    """
    _, a, b, eixo = _como_elipse(elipse)
    return (a, b) if eixo == "x" else (b, a)


def _pontos_da_elipse(
    elipse: Elipse, quantidade: int = 300
) -> tuple[np.ndarray, np.ndarray]:
    """Devolve os x e os y de `quantidade` pontos da elipse (o último repete o
    primeiro, para a linha se fechar).

    Usa as equações paramétricas da elipse, x = x0 + (semieixo horizontal)·cos t e
    y = y0 + (semieixo vertical)·sen t, estudadas no notebook 11: é a circunferência
    "achatada".
    """
    centro, _, _, _ = _como_elipse(elipse)
    horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    t = np.linspace(0, 2 * np.pi, quantidade + 1)
    return centro[0] + horizontal * np.cos(t), centro[1] + vertical * np.sin(t)


def _como_hiperbole(hiperbole: Hiperbole) -> tuple[np.ndarray, float, float, str]:
    """Confere que a hipérbole é uma tupla (centro, a, b, eixo) válida e devolve as partes.

    Regras (notebook 12): a e b positivos (qualquer um pode ser o maior) e eixo igual a
    "x" (eixo real horizontal) ou "y" (eixo real vertical).
    """
    try:
        centro, a, b, eixo = hiperbole
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        raise ValueError(
            "Uma hipérbole é guardada como a tupla (centro, a, b, eixo), por exemplo "
            f'((0, 0), 4, 3, "x"), mas recebi {hiperbole!r}.'
        ) from None
    if eixo not in ("x", "y"):
        raise ValueError(
            'O eixo da hipérbole precisa ser "x" (eixo real horizontal) ou "y" (eixo '
            f"real vertical), mas recebi {eixo!r}."
        )
    if a <= 0 or b <= 0:
        raise ValueError("Os semieixos a e b de uma hipérbole precisam ser positivos.")
    return _como_ponto_2d(centro), a, b, eixo


def _pontos_dos_ramos_da_hiperbole(
    hiperbole: Hiperbole,
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    quantidade: int = 801,
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Devolve os x e os y dos pontos de cada ramo que aparecem perto da janela.

    Usa uma parametrização com as funções hiperbólicas cosh e senh (cosseno e seno
    hiperbólicos), que você vai conhecer no módulo 11: com o eixo real horizontal,
    x = x0 ± a·cosh s e y = y0 + b·senh s. Ela funciona porque cosh² s − senh² s = 1,
    do mesmo jeito que cos² t + sen² t = 1 funciona para a elipse. (No notebook 12 você
    vê outra parametrização, com secante e tangente.)

    O parâmetro s vai de −s_max a s_max, com s_max grande o bastante para a curva sair
    da janela. Depois, ficam só os pontos de uma janela um pouco maior que a visível: o
    Plotly corta o que sobra na borda, e a linha não termina antes da borda.

    Retorna uma lista com um par (xs, ys) para cada ramo que aparece (0, 1 ou 2 ramos).
    """
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    x0, y0 = centro
    # A janela "com folga": metade do tamanho visível a mais para cada lado.
    folga_x, folga_y = 0.5 * (x_max - x_min), 0.5 * (y_max - y_min)
    x_min, x_max = x_min - folga_x, x_max + folga_x
    y_min, y_max = y_min - folga_y, y_max + folga_y
    # Até onde a curva precisa ir: a maior distância do centro até a janela com folga.
    alcance_x = max(abs(x_min - x0), abs(x_max - x0))
    alcance_y = max(abs(y_min - y0), abs(y_max - y0))
    if eixo == "x":
        # x = x0 ± a·cosh s precisa passar de alcance_x; y = y0 + b·senh s, de alcance_y.
        s_max = max(math.acosh(max(alcance_x / a, 1.0)), math.asinh(alcance_y / b))
    else:
        s_max = max(math.acosh(max(alcance_y / a, 1.0)), math.asinh(alcance_x / b))
    s = np.linspace(-s_max - 0.1, s_max + 0.1, quantidade)
    ramos = []
    for lado in (-1, 1):   # o ramo da esquerda (ou de baixo) e o da direita (ou de cima)
        if eixo == "x":
            xs, ys = x0 + lado * a * np.cosh(s), y0 + b * np.sinh(s)
        else:
            xs, ys = x0 + b * np.sinh(s), y0 + lado * a * np.cosh(s)
        dentro = (xs >= x_min) & (xs <= x_max) & (ys >= y_min) & (ys <= y_max)
        # Os pontos de um ramo que caem numa janela retangular formam um único pedaço
        # seguido da lista, então basta ficar com eles.
        if np.count_nonzero(dentro) >= 2:
            ramos.append((xs[dentro], ys[dentro]))
    return ramos


def _como_parabola(parabola: Parabola) -> tuple[np.ndarray, float, str]:
    """Confere que a parábola é uma tupla (vertice, p, abertura) válida e devolve as
    partes.

    Regras (notebook 13): p positivo e abertura igual a "cima", "baixo", "direita" ou
    "esquerda".
    """
    try:
        vertice, p, abertura = parabola
        p = float(p)
    except (TypeError, ValueError):
        raise ValueError(
            "Uma parábola é guardada como a tupla (vertice, p, abertura), por exemplo "
            f'((0, 0), 4, "cima"), mas recebi {parabola!r}.'
        ) from None
    if abertura not in _ABERTURAS:
        raise ValueError(
            'A abertura da parábola precisa ser "cima", "baixo", "direita" ou '
            f'"esquerda", mas recebi {abertura!r}.'
        )
    if p <= 0:
        raise ValueError(
            "O parâmetro p de uma parábola (a distância do foco à diretriz) precisa "
            "ser positivo."
        )
    return _como_ponto_2d(vertice), p, abertura


def _pontos_da_parabola(
    parabola: Parabola,
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    trecho: tuple[float, float] | None = None,
    quantidade: int = 801,
) -> tuple[np.ndarray, np.ndarray] | None:
    """Devolve os x e os y dos pontos da parábola que aparecem perto da janela.

    Usa as equações paramétricas mais simples possíveis: andamos t na direção
    perpendicular ao eixo, a partir do vértice, e a outra coordenada sai da equação
    reduzida. Para a parábola que abre para cima, x = x0 + t e y = y0 + t²/(2p); nas
    outras aberturas, trocam-se o sinal e (nas "deitadas") os papéis de x e y.

    O intervalo de t é escolhido para cobrir só a janela (com uma folga): assim os
    pontos ficam concentrados na parte visível, e a curva sai lisa.

    Parâmetros:
        trecho: se dado, (t_min, t_max) limita os valores de t: só a parte da curva
            com a coordenada perpendicular ao eixo entre x0 + t_min e x0 + t_max (ou
            y0 + ..., nas deitadas) é desenhada.

    Retorna o par (xs, ys), ou None se a parábola não aparecer na janela.
    """
    vertice, p, abertura = _como_parabola(parabola)
    x0, y0 = vertice
    folga_x, folga_y = 0.5 * (x_max - x_min), 0.5 * (y_max - y_min)
    x_min, x_max = x_min - folga_x, x_max + folga_x
    y_min, y_max = y_min - folga_y, y_max + folga_y
    deitada = abertura in ("direita", "esquerda")
    sentido = 1 if abertura in ("cima", "direita") else -1
    # u: a coordenada perpendicular ao eixo (x nas "em pé", y nas deitadas);
    # w: a coordenada ao longo do eixo. A curva é w = w0 + sentido·t²/(2p), u = u0 + t.
    if deitada:
        u0, w0 = y0, x0
        u_min, u_max, w_min, w_max = y_min, y_max, x_min, x_max
    else:
        u0, w0 = x0, y0
        u_min, u_max, w_min, w_max = x_min, x_max, y_min, y_max
    # Até onde a curva vai ao longo do eixo dentro da janela: |t| <= √(2p·alcance).
    alcance = (w_max - w0) if sentido == 1 else (w0 - w_min)
    if alcance <= 0:
        return None   # a janela fica toda "atrás" do vértice: a curva não aparece
    t_limite = math.sqrt(2 * p * alcance)
    t_inicio = max(-t_limite, u_min - u0)
    t_fim = min(t_limite, u_max - u0)
    if trecho is not None:
        t_inicio = max(t_inicio, float(trecho[0]))
        t_fim = min(t_fim, float(trecho[1]))
    if t_inicio >= t_fim:
        return None
    t = np.linspace(t_inicio, t_fim, quantidade)
    u = u0 + t
    w = w0 + sentido * t**2 / (2 * p)
    return (w, u) if deitada else (u, w)


def _como_conica(
    coeficientes: Conica, exigir_segundo_grau: bool = True
) -> tuple[float, float, float, float, float, float]:
    """Confere que os coeficientes são seis números (A, B, C, D, E, F) e devolve-os.

    Sem os termos do 2º grau (A = B = C = 0), a equação não é de uma cônica. Com
    exigir_segundo_grau=False esse caso é aceito (útil só para escrever o texto).
    """
    try:
        numeros = tuple(float(numero) for numero in coeficientes)
    except (TypeError, ValueError):
        numeros = ()
    if len(numeros) != 6:
        raise ValueError(
            "Uma equação do 2º grau é guardada como a tupla (A, B, C, D, E, F) de "
            f"Ax² + Bxy + Cy² + Dx + Ey + F = 0, mas recebi {coeficientes!r}."
        )
    if exigir_segundo_grau and all(abs(numero) < TOLERANCIA for numero in numeros[:3]):
        raise ValueError(
            "Sem termos do 2º grau, a equação não é de uma cônica: é uma reta "
            "(notebook 04)."
        )
    return numeros


def _valores_compactos(valores: np.ndarray) -> np.ndarray:
    """Guarda os valores de uma grade como inteiros de −100 a 100 (1 byte cada).

    Usada por `desenhar_conica_geral`: a grade tem 160 mil números, e guardá-los com
    todas as casas decimais deixaria cada figura (e o notebook) pesada demais. Para
    desenhar a curva de nível zero, só importam os valores PERTO da curva (onde o
    sinal troca): eles são divididos por uma escala que os deixa entre −90 e 90 e
    arredondados. Longe da curva, os valores "estouram" o limite e viram ±100, o que
    não muda nada no desenho: lá só o sinal importa.
    """
    sinal = np.sign(valores)
    # Os pontos da grade vizinhos de um ponto com o sinal trocado (na horizontal ou na
    # vertical) ficam "perto da curva".
    perto = np.zeros(valores.shape, dtype=bool)
    troca_h = sinal[:, 1:] != sinal[:, :-1]
    troca_v = sinal[1:, :] != sinal[:-1, :]
    perto[:, 1:] |= troca_h
    perto[:, :-1] |= troca_h
    perto[1:, :] |= troca_v
    perto[:-1, :] |= troca_v
    maior_perto = np.abs(valores[perto]).max() if perto.any() else 0.0
    escala = maior_perto / 90 if maior_perto > 0 else 1.0
    return np.clip(np.round(valores / escala), -100, 100).astype(np.int8)


def _recortar_reta_na_janela(
    a: Ponto, b: Ponto, x_min: float, x_max: float, y_min: float, y_max: float
) -> tuple[np.ndarray, np.ndarray] | None:
    """Encontra o pedaço da reta AB que aparece dentro da janela retangular.

    A reta é percorrida na forma P = A + t·(B − A): cada número real t dá um ponto
    dela (é o `ponto_do_segmento` do notebook 01, agora com qualquer t). Para cada
    eixo, descobrimos o intervalo de valores de t em que o ponto fica entre o mínimo
    e o máximo daquele eixo. O pedaço visível corresponde aos t que servem nos DOIS
    eixos ao mesmo tempo (a interseção dos dois intervalos).

    Retorna as duas pontas do pedaço visível, ou None se a reta passa fora da janela.
    """
    pa, pb = _como_ponto_2d(a), _como_ponto_2d(b)
    direcao = pb - pa
    t_inicio, t_fim = -np.inf, np.inf
    for eixo, (minimo, maximo) in enumerate([(x_min, x_max), (y_min, y_max)]):
        if abs(direcao[eixo]) < TOLERANCIA:
            # A reta não anda nesta direção (é vertical, para o eixo x, ou horizontal,
            # para o eixo y): ou ela está inteira dentro da faixa, ou inteira fora.
            if not minimo <= pa[eixo] <= maximo:
                return None
            continue
        # Os valores de t em que a reta cruza as duas bordas deste eixo.
        t1 = (minimo - pa[eixo]) / direcao[eixo]
        t2 = (maximo - pa[eixo]) / direcao[eixo]
        t_inicio = max(t_inicio, min(t1, t2))
        t_fim = min(t_fim, max(t1, t2))
    if t_inicio > t_fim:
        return None
    return pa + t_inicio * direcao, pa + t_fim * direcao


# ==================================================================================
# Figura e exibição
# ==================================================================================
def criar_plano_cartesiano(
    titulo: str | None = None,
    x_min: float = -6,
    x_max: float = 6,
    y_min: float = -6,
    y_max: float = 6,
    grade: bool = True,
    altura: int = 500,
    rotulo_x: str = "x",
    rotulo_y: str = "y",
    passo: float | None = None,
) -> go.Figure:
    """Cria um plano cartesiano vazio, com eixos, grade e o visual padrão do módulo.

    A escala é a mesma nos dois eixos (uma unidade em x tem o mesmo tamanho que uma
    unidade em y): assim um quadrado parece quadrado e um ângulo reto parece reto.
    Os intervalos são fixos, para a figura não "pular" quando um ponto se move.

    Parâmetros:
        titulo: texto que aparece no alto da figura (opcional).
        x_min, x_max: o intervalo visível no eixo x.
        y_min, y_max: o intervalo visível no eixo y.
        grade: se False, esconde as linhas da grade (os eixos continuam).
        altura: altura da figura, em pixels.
        rotulo_x: nome escrito na ponta positiva do eixo x, por exemplo "x (m)".
        rotulo_y: nome escrito na ponta positiva do eixo y.
        passo: distância entre as marcações dos eixos (e as linhas da grade). Com
            None, as marcações vão de 1 em 1 quando o intervalo tem até 20
            unidades; acima disso, o Plotly escolhe sozinho.

    Retorna:
        Uma figura do Plotly (`go.Figure`), pronta para receber desenhos.

    Levanta:
        ValueError: se algum intervalo estiver invertido (mínimo maior ou igual ao
            máximo), ou se o passo não for positivo.

    Exemplo:
        >>> fig = criar_plano_cartesiano(titulo="Pontos no plano", x_min=-2, x_max=10)
        >>> terreno = criar_plano_cartesiano(
        ...     x_min=-40, x_max=200, y_min=-30, y_max=170, rotulo_x="x (m)",
        ...     rotulo_y="y (m)", passo=20,
        ... )
    """
    if x_min >= x_max or y_min >= y_max:
        raise ValueError(
            "Cada intervalo precisa ter o mínimo menor que o máximo, "
            "por exemplo x_min=-6 e x_max=6."
        )
    if passo is not None and passo <= 0:
        raise ValueError("O passo entre as marcações dos eixos precisa ser positivo.")

    cor_da_grade = _cor_transparente(CORES["grade"], _OPACIDADE_GRADE)
    cor_do_eixo = _cor_transparente(CORES["eixo"], _OPACIDADE_EIXO)

    def configurar_eixo(minimo: float, maximo: float) -> dict:
        # Com o passo pedido, usamos ele. Sem passo: marcações de 1 em 1 quando
        # cabem bem; senão, o Plotly escolhe sozinho.
        if passo is not None:
            marcacao = passo
        else:
            marcacao = 1 if maximo - minimo <= 20 else None
        return dict(
            range=[minimo, maximo],
            dtick=marcacao,
            showgrid=grade,
            gridcolor=cor_da_grade,
            zeroline=True,               # a "linha do zero" é o próprio eixo
            zerolinecolor=cor_do_eixo,
            zerolinewidth=2,
            color=NORD["nord4"],         # cor dos números dos eixos
            # "domain": para manter a escala igual, o Plotly encolhe a área do
            # gráfico em vez de mudar os intervalos pedidos.
            constrain="domain",
        )

    fig = go.Figure()
    fig.update_layout(
        title=dict(text=titulo, x=0.5) if titulo else None,
        height=altura,
        paper_bgcolor=CORES["fundo"],
        plot_bgcolor=CORES["fundo"],
        font=dict(color=CORES["texto"], size=13),
        margin=dict(l=60, r=20, b=50, t=50 if titulo else 20),
        showlegend=False,
        hovermode="closest",
        hoverlabel=dict(bgcolor=NORD["nord1"], font=dict(color=CORES["texto"])),
        xaxis=configurar_eixo(x_min, x_max),
        yaxis=configurar_eixo(y_min, y_max),
    )
    # Escala igual: o eixo y fica "preso" ao eixo x, com razão 1.
    fig.update_yaxes(scaleanchor="x", scaleratio=1)

    # Os nomes dos eixos ("x" e "y", por padrão) nas pontas positivas. Se o zero
    # estiver fora do intervalo visível, o nome fica na borda mais próxima.
    y_do_eixo_x = min(max(0, y_min), y_max)
    x_do_eixo_y = min(max(0, x_min), x_max)
    fig.add_annotation(
        x=x_max, y=y_do_eixo_x, text=f"<i>{rotulo_x}</i>", showarrow=False,
        xanchor="right", yanchor="bottom", font=dict(size=16, color=CORES["texto"]),
    )
    fig.add_annotation(
        x=x_do_eixo_y, y=y_max, text=f"<i>{rotulo_y}</i>", showarrow=False,
        xanchor="left", yanchor="top", xshift=4,
        font=dict(size=16, color=CORES["texto"]),
    )
    return fig


def criar_grafico(
    titulo: str | None = None,
    rotulo_x: str | None = None,
    rotulo_y: str | None = None,
    altura: int = 400,
    proporcao_igual: bool = False,
) -> go.Figure:
    """Cria um gráfico 2D vazio, para curvas que não são figuras geométricas.

    É a mesma função do `utils_3d.py` (módulo 06), com o mesmo nome e os mesmos
    parâmetros. Use-a, por exemplo, para o gráfico de uma conta em função de uma
    coordenada. Ao contrário de `criar_plano_cartesiano`, aqui cada eixo se ajusta
    sozinho ao espaço disponível (a escala NÃO é igual nos dois eixos, a menos que
    você peça) e os intervalos não são fixos.

    Parâmetros:
        titulo: texto que aparece no alto do gráfico (opcional).
        rotulo_x: nome do eixo horizontal (opcional).
        rotulo_y: nome do eixo vertical (opcional).
        altura: altura do gráfico, em pixels.
        proporcao_igual: se True, uma unidade no eixo vertical tem o mesmo tamanho
            que uma unidade no eixo horizontal.

    Retorna:
        Uma figura do Plotly (`go.Figure`), pronta para receber curvas e pontos.

    Exemplo:
        >>> fig = criar_grafico(rotulo_x="altura de C", rotulo_y="D")
    """
    # A grade usa a cor de apoio bem transparente: ela ajuda a ler os valores sem
    # chamar mais atenção do que a curva.
    grade = _cor_transparente(CORES["grade"], _OPACIDADE_GRADE)
    eixo = _cor_transparente(CORES["eixo"], _OPACIDADE_EIXO)
    fig = go.Figure()
    fig.update_layout(
        title=dict(text=titulo, x=0.5) if titulo else None,
        height=altura,
        paper_bgcolor=CORES["fundo"],
        plot_bgcolor=CORES["fundo"],
        font=dict(color=CORES["texto"], size=13),
        margin=dict(l=60, r=20, b=50, t=50 if titulo else 20),
        showlegend=True,
        hovermode="closest",
        hoverlabel=dict(bgcolor=NORD["nord1"], font=dict(color=CORES["texto"])),
        xaxis=dict(title=rotulo_x, gridcolor=grade, zerolinecolor=eixo,
                   color=NORD["nord4"]),
        yaxis=dict(title=rotulo_y, gridcolor=grade, zerolinecolor=eixo,
                   color=NORD["nord4"]),
    )
    if proporcao_igual:
        # O eixo y fica "preso" ao eixo x, com a mesma escala (razão 1).
        fig.update_layout(yaxis=dict(scaleanchor="x", scaleratio=1))
    return fig


def mostrar(fig: go.Figure) -> None:
    """Exibe a figura no notebook (sem o logotipo do Plotly na barra de botões).

    Parâmetros:
        fig: a figura a exibir.

    Exemplo:
        >>> mostrar(fig)
    """
    fig.show(config={"displaylogo": False})


# ==================================================================================
# Desenho no plano
# ==================================================================================
def desenhar_ponto(
    fig: go.Figure,
    ponto: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
    tamanho: float = 9,
    mostrar_coordenadas: bool = False,
    posicao_rotulo: str = "top right",
) -> go.Figure:
    """Desenha um ponto, com um rótulo opcional ao lado.

    Ao passar o mouse sobre o ponto, a figura mostra o nome e as coordenadas dele,
    por exemplo A(2, 3).

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        ponto: a posição do ponto, como (x, y).
        rotulo: nome do ponto, por exemplo "A" (opcional).
        cor: cor do ponto. Se não for informada, usa CORES["ponto"].
        tamanho: tamanho do marcador.
        mostrar_coordenadas: se True, escreve as coordenadas junto do nome, como
            "A(2, 3)" ou, com decimais, "M(1,5; 2)".
        posicao_rotulo: onde o texto fica em relação ao ponto, no formato do Plotly
            ("top right", "bottom center", "middle left" etc.).

    Retorna:
        A mesma figura, com o ponto desenhado.

    Exemplo:
        >>> fig = desenhar_ponto(fig, (2, 3), rotulo="A", mostrar_coordenadas=True)
    """
    x, y = _como_ponto_2d(ponto)
    cor = cor or CORES["ponto"]
    texto = _formatar_ponto(rotulo, (x, y)) if mostrar_coordenadas else rotulo
    fig.add_trace(
        go.Scatter(
            x=[x], y=[y],
            mode="markers+text" if texto else "markers",
            marker=dict(size=tamanho, color=cor),
            text=[texto] if texto else None,
            textposition=posicao_rotulo,
            textfont=dict(color=cor, size=14),
            # O texto que aparece ao passar o mouse: "A(2, 3)". O "<extra></extra>"
            # esconde a caixinha extra que o Plotly mostraria ao lado.
            hovertemplate=_formatar_ponto(rotulo, (x, y)) + "<extra></extra>",
            # Deixa o texto de um ponto perto da borda aparecer inteiro, sem ser cortado.
            cliponaxis=False,
            showlegend=False,
        )
    )
    return fig


def desenhar_pontos(
    fig: go.Figure,
    pontos: Sequence[Ponto],
    rotulos: Sequence[str] | None = None,
    cor: str | None = None,
    tamanho: float = 9,
    mostrar_coordenadas: bool = False,
) -> go.Figure:
    """Desenha vários pontos de uma vez.

    Parâmetros:
        fig: a figura.
        pontos: lista de pontos, cada um como (x, y).
        rotulos: lista de nomes, na mesma ordem dos pontos (opcional).
        cor: cor dos pontos. Se não for informada, usa CORES["ponto"].
        tamanho: tamanho dos marcadores.
        mostrar_coordenadas: se True, escreve as coordenadas junto de cada nome.

    Retorna:
        A mesma figura, com os pontos desenhados.

    Levanta:
        ValueError: se a lista de rótulos não tiver um nome para cada ponto.

    Exemplo:
        >>> fig = desenhar_pontos(fig, [(0, 0), (3, 4)], rotulos=["O", "P"])
    """
    if rotulos is not None and len(rotulos) != len(pontos):
        raise ValueError("A lista de rótulos precisa ter um nome para cada ponto.")
    for indice, ponto in enumerate(pontos):
        rotulo = rotulos[indice] if rotulos is not None else None
        fig = desenhar_ponto(
            fig, ponto, rotulo=rotulo, cor=cor, tamanho=tamanho,
            mostrar_coordenadas=mostrar_coordenadas,
        )
    return fig


def desenhar_segmento(
    fig: go.Figure,
    inicio: Ponto,
    fim: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 3,
    tracejado: bool = False,
) -> go.Figure:
    """Desenha o segmento de reta que liga dois pontos.

    Parâmetros:
        fig: a figura.
        inicio: uma das pontas do segmento, como (x, y).
        fim: a outra ponta.
        rotulo: texto escrito no meio do segmento, um pouco afastado dele (opcional).
        cor: cor do segmento. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.

    Retorna:
        A mesma figura, com o segmento desenhado.

    Exemplo:
        >>> fig = desenhar_segmento(fig, (0, 0), (4, 3), rotulo="5")
    """
    a = _como_ponto_2d(inicio)
    b = _como_ponto_2d(fim)
    cor = cor or CORES["reta"]
    fig.add_trace(
        go.Scatter(
            x=[a[0], b[0]], y=[a[1], b[1]],
            mode="lines",
            line=dict(color=cor, width=espessura, dash="dash" if tracejado else "solid"),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulo:
        # O texto vai para o meio do segmento, empurrado para o lado de cima (ou para
        # a direita, se o segmento for vertical), para não ficar em cima da linha.
        meio = (a + b) / 2
        direcao = b - a
        lado = np.array([-direcao[1], direcao[0]])   # perpendicular ao segmento
        if lado[1] < 0 or (lado[1] == 0 and lado[0] < 0):
            lado = -lado
        fig = _escrever(
            fig, meio, rotulo, cor, 14,
            posicao_do_texto=_posicao_do_texto(lado[0], lado[1]),
        )
    return fig


def desenhar_poligono(
    fig: go.Figure,
    vertices: Sequence[Ponto],
    rotulos: Sequence[str] | None = None,
    cor: str | None = None,
    preenchido: bool = True,
    opacidade: float = 0.2,
    espessura: float = 2,
) -> go.Figure:
    """Desenha um polígono fechado, com o interior pintado (opcional).

    Parâmetros:
        fig: a figura.
        vertices: os vértices, cada um como (x, y), na ordem do contorno. Não é
            preciso repetir o primeiro no fim: o polígono é fechado automaticamente.
        rotulos: nomes dos vértices, na mesma ordem (opcional). Com eles, os vértices
            são marcados e nomeados, com o nome do lado de fora do polígono.
        cor: cor do contorno e do interior. Se não for informada, usa CORES["solido"].
        preenchido: se True, pinta o interior.
        opacidade: opacidade do interior, de 0 a 1 (o contorno fica opaco).
        espessura: espessura do contorno.

    Retorna:
        A mesma figura, com o polígono desenhado.

    Levanta:
        ValueError: se houver menos de 3 vértices, ou se a lista de rótulos não
            tiver um nome para cada vértice.

    Exemplo:
        >>> fig = desenhar_poligono(fig, [(0, 0), (4, 0), (1, 3)], rotulos=["A", "B", "C"])
    """
    if len(vertices) < 3:
        raise ValueError("Um polígono precisa de pelo menos 3 vértices.")
    if rotulos is not None and len(rotulos) != len(vertices):
        raise ValueError("A lista de rótulos precisa ter um nome para cada vértice.")
    cor = cor or CORES["solido"]
    pontos = [_como_ponto_2d(v) for v in vertices]
    # Repetimos o primeiro vértice no fim da lista para a linha "voltar" ao início.
    xs = [p[0] for p in pontos] + [pontos[0][0]]
    ys = [p[1] for p in pontos] + [pontos[0][1]]
    fig.add_trace(
        go.Scatter(
            x=xs, y=ys,
            mode="lines",
            # "toself" pinta a região cercada pela própria linha.
            fill="toself" if preenchido else None,
            fillcolor=_cor_transparente(cor, opacidade) if preenchido else None,
            line=dict(color=cor, width=espessura),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulos is not None:
        # Para escrever cada nome do lado de fora, olhamos para onde o vértice fica
        # em relação ao "meio" do polígono (a média dos vértices, usada aqui só para
        # posicionar os textos).
        meio = np.mean(pontos, axis=0)
        for ponto, rotulo in zip(pontos, rotulos):
            direcao = ponto - meio
            fig = desenhar_ponto(
                fig, ponto, rotulo=rotulo, cor=cor,
                posicao_rotulo=_posicao_do_texto(direcao[0], direcao[1]),
            )
    return fig


def desenhar_poligonal(
    fig: go.Figure,
    pontos: Sequence[Ponto],
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 3,
    tracejado: bool = False,
    fechar: bool = False,
) -> go.Figure:
    """Desenha uma linha poligonal: liga os pontos com segmentos, na ordem da lista.

    É assim que o computador desenha uma curva qualquer (o rastro de um ponto que se
    move, por exemplo): com muitos pontos bem próximos, os segmentos ficam tão curtos
    que a linha parece lisa. Ao contrário de `desenhar_poligono`, a linha não é
    fechada (a menos que você peça) e o interior não é pintado.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        pontos: os pontos da linha, cada um como (x, y), na ordem do percurso.
        rotulo: texto escrito junto do último ponto (opcional).
        cor: cor da linha. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        fechar: se True, liga também o último ponto ao primeiro.

    Retorna:
        A mesma figura, com a linha desenhada. Com menos de 2 pontos não há linha, e
        a figura volta sem mudanças.

    Exemplo:
        >>> fig = desenhar_poligonal(fig, [(0, 0), (1, 1), (2, 0), (3, 1)])
    """
    if len(pontos) < 2:
        return fig
    coordenadas = [_como_ponto_2d(p) for p in pontos]
    if fechar:
        # Repetimos o primeiro ponto no fim: a caneta volta ao começo.
        coordenadas.append(coordenadas[0])
    cor = cor or CORES["reta"]
    fig.add_trace(
        go.Scatter(
            x=[p[0] for p in coordenadas], y=[p[1] for p in coordenadas],
            mode="lines",
            line=dict(color=cor, width=espessura, dash="dash" if tracejado else "solid"),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulo:
        fig = _escrever(fig, coordenadas[-1], rotulo, cor, 14,
                        posicao_do_texto="top right")
    return fig


def desenhar_sentido_de_percurso(
    fig: go.Figure,
    vertices: Sequence[Ponto],
    cor: str | None = None,
    fechado: bool = True,
) -> go.Figure:
    """Desenha uma setinha no meio de cada lado, mostrando a ordem dos vértices.

    Cada seta vai de 40% a 60% do caminho entre um vértice e o seguinte (com o
    `ponto_do_segmento` do notebook 01), apontando para o vértice seguinte na lista.

    Atenção: esta função NÃO decide se o percurso é horário ou anti-horário. Ela só
    mostra a ordem em que os vértices foram dados. Descobrir o sentido é com você.

    Parâmetros:
        fig: a figura.
        vertices: os vértices, cada um como (x, y), na ordem do percurso.
        cor: cor das setas. Se não for informada, usa CORES["texto"].
        fechado: se True, desenha também a seta do último vértice de volta ao
            primeiro (o percurso de um polígono). Se False, o percurso termina no
            último vértice.

    Retorna:
        A mesma figura, com as setas desenhadas.

    Levanta:
        ValueError: se houver menos de 2 vértices.

    Exemplo:
        >>> fig = desenhar_sentido_de_percurso(fig, [(0, 0), (4, 0), (1, 3)])
    """
    if len(vertices) < 2:
        raise ValueError("Um percurso precisa de pelo menos 2 vértices.")
    cor = cor or CORES["texto"]
    pontos = [_como_ponto_2d(v) for v in vertices]
    quantidade_de_lados = len(pontos) if fechado else len(pontos) - 1
    for i in range(quantidade_de_lados):
        # O "% len(pontos)" faz o vértice depois do último ser o primeiro.
        atual, seguinte = pontos[i], pontos[(i + 1) % len(pontos)]
        fig = desenhar_seta(
            fig,
            ponto_do_segmento(atual, seguinte, 0.4),
            ponto_do_segmento(atual, seguinte, 0.6),
            cor=cor, espessura=2.5,
        )
    return fig


def desenhar_seta(
    fig: go.Figure,
    inicio: Ponto,
    fim: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
) -> go.Figure:
    """Desenha uma seta que sai de `inicio` e tem a ponta em `fim`.

    No notebook 03 ela será usada para representar vetores.

    Parâmetros:
        fig: a figura.
        inicio: o ponto de onde a seta sai, como (x, y).
        fim: o ponto onde fica a ponta da seta.
        rotulo: texto escrito perto do meio da seta, um pouco afastado dela
            (opcional).
        cor: cor da seta. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.

    Retorna:
        A mesma figura, com a seta desenhada. Se `inicio` e `fim` forem o mesmo
        ponto, não há seta para desenhar e a figura volta sem mudanças.

    Exemplo:
        >>> fig = desenhar_seta(fig, (1, 1), (4, 3), rotulo="AB")
    """
    a = _como_ponto_2d(inicio)
    b = _como_ponto_2d(fim)
    if np.all(np.abs(b - a) < TOLERANCIA):
        return fig
    cor = cor or CORES["reta"]
    # No Plotly, uma seta é uma "anotação": (ax, ay) é a cauda e (x, y) é a ponta.
    # O "axref"/"ayref" igual a "x"/"y" diz que a cauda também é dada em coordenadas
    # do gráfico (e não em pixels).
    fig.add_annotation(
        x=b[0], y=b[1], ax=a[0], ay=a[1],
        xref="x", yref="y", axref="x", ayref="y",
        text="", showarrow=True,
        arrowhead=2, arrowsize=1.2, arrowwidth=espessura, arrowcolor=cor,
    )
    if rotulo:
        # Como em desenhar_segmento: o texto vai para o meio, empurrado para o lado.
        meio = (a + b) / 2
        direcao = b - a
        lado = np.array([-direcao[1], direcao[0]])
        if lado[1] < 0 or (lado[1] == 0 and lado[0] < 0):
            lado = -lado
        fig = _escrever(
            fig, meio, rotulo, cor, 14,
            posicao_do_texto=_posicao_do_texto(lado[0], lado[1]),
        )
    return fig


def desenhar_reta_por_dois_pontos(
    fig: go.Figure,
    a: Ponto,
    b: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = True,
) -> go.Figure:
    """Desenha a reta que passa por A e B, atravessando toda a janela da figura.

    As equações da reta são estudadas no notebook 04. Aqui a reta é só desenhada (a
    partir do notebook 05, `desenhar_reta_da_equacao` desenha a reta direto da
    equação geral).

    A janela é lida dos intervalos da figura (os x_min, x_max, y_min e y_max usados
    em `criar_plano_cartesiano`). Se a reta passar fora da janela, nada é desenhado.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        a: um ponto da reta, como (x, y).
        b: outro ponto da reta, diferente de A.
        rotulo: nome da reta, escrito perto de uma das pontas visíveis (opcional).
        cor: cor da reta. Se não for informada, usa CORES["apoio"].
        espessura: espessura da linha.
        tracejado: se True (o padrão), desenha a linha tracejada.

    Retorna:
        A mesma figura, com a reta desenhada.

    Levanta:
        ValueError: se A e B forem o mesmo ponto, ou se a figura não tiver os
            intervalos dos eixos definidos.

    Exemplo:
        >>> fig = desenhar_reta_por_dois_pontos(fig, (-3, -2), (4, 1), rotulo="r")
    """
    pa, pb = _como_ponto_2d(a), _como_ponto_2d(b)
    if np.all(np.abs(pb - pa) < TOLERANCIA):
        raise ValueError(
            "Os dois pontos são iguais: é preciso dois pontos distintos para "
            "determinar uma reta."
        )
    if fig.layout.xaxis.range is None or fig.layout.yaxis.range is None:
        raise ValueError(
            "A figura precisa ter os intervalos dos eixos definidos: crie-a com "
            "criar_plano_cartesiano."
        )
    x_min, x_max = fig.layout.xaxis.range
    y_min, y_max = fig.layout.yaxis.range
    pedaco = _recortar_reta_na_janela(pa, pb, x_min, x_max, y_min, y_max)
    if pedaco is None:
        return fig
    inicio, fim = pedaco
    cor = cor or CORES["apoio"]
    fig.add_trace(
        go.Scatter(
            x=[inicio[0], fim[0]], y=[inicio[1], fim[1]],
            mode="lines",
            line=dict(color=cor, width=espessura, dash="dash" if tracejado else "solid"),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulo:
        # O nome fica perto de uma das pontas (a 8% do comprimento visível), do lado
        # de cima da reta (ou à direita, se ela for vertical).
        posicao = inicio + 0.92 * (fim - inicio)
        direcao = fim - inicio
        lado = np.array([-direcao[1], direcao[0]])
        if lado[1] < 0 or (lado[1] == 0 and lado[0] < 0):
            lado = -lado
        fig = _escrever(
            fig, posicao, rotulo, cor, 14,
            posicao_do_texto=_posicao_do_texto(lado[0], lado[1]),
        )
    return fig


def desenhar_reta_da_equacao(
    fig: go.Figure,
    reta: Reta,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = False,
    mostrar_equacao: bool = False,
) -> go.Figure:
    """Desenha a reta de equação geral ax + by + c = 0, dada como a tupla (a, b, c).

    Deduzida no notebook 04. No próprio notebook 04, desenhe as retas calculando dois
    pontos e usando `desenhar_reta_por_dois_pontos`.

    Por dentro, a função acha um ponto da reta (`ponto_da_reta`), anda dali um vetor
    diretor (`vetor_diretor`) para obter um segundo ponto e chama
    `desenhar_reta_por_dois_pontos`. Só pode ser usada a partir do notebook 05.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        reta: a tupla (a, b, c), com a e b não ambos nulos.
        rotulo: nome da reta, por exemplo "r" (opcional).
        cor: cor da reta. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        mostrar_equacao: se True, o texto perto da borda da janela inclui a equação
            geral, por exemplo "r: 3x − 4y + 10 = 0".

    Retorna:
        A mesma figura, com a reta desenhada.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> fig = desenhar_reta_da_equacao(fig, (3, -4, 10), rotulo="r",
        ...                                mostrar_equacao=True)
    """
    a, b, c = _como_reta(reta)
    inicio = ponto_da_reta((a, b, c))
    fim = inicio + vetor_diretor((a, b, c))
    texto = rotulo
    if mostrar_equacao:
        equacao = texto_equacao_geral(a, b, c)
        texto = f"{rotulo}: {equacao}" if rotulo else equacao
    return desenhar_reta_por_dois_pontos(
        fig, inicio, fim, rotulo=texto, cor=cor or CORES["reta"],
        espessura=espessura, tracejado=tracejado,
    )


def desenhar_projecoes(
    fig: go.Figure, ponto: Ponto, cor: str | None = None
) -> go.Figure:
    """Desenha as linhas tracejadas que ligam um ponto aos dois eixos.

    A linha vertical desce (ou sobe) até o eixo x, na abscissa do ponto; a linha
    horizontal vai até o eixo y, na ordenada do ponto. Elas mostram de onde vêm as
    coordenadas.

    Parâmetros:
        fig: a figura.
        ponto: o ponto, como (x, y).
        cor: cor das linhas. Se não for informada, usa CORES["projecao"].

    Retorna:
        A mesma figura, com as duas linhas desenhadas.

    Exemplo:
        >>> fig = desenhar_projecoes(fig, (3, 2))
    """
    x, y = _como_ponto_2d(ponto)
    cor = cor or CORES["projecao"]
    for fim in [(x, 0), (0, y)]:   # até o eixo x e até o eixo y
        fig.add_trace(
            go.Scatter(
                x=[x, fim[0]], y=[y, fim[1]],
                mode="lines",
                line=dict(color=cor, width=1.5, dash="dot"),
                opacity=_OPACIDADE_PROJECAO,
                hoverinfo="skip",
                showlegend=False,
            )
        )
    return fig


def desenhar_triangulo_das_diferencas(
    fig: go.Figure, a: Ponto, b: Ponto, rotulos: bool = True
) -> go.Figure:
    """Desenha o triângulo retângulo "escondido" entre dois pontos A e B.

    São os dois caminhos paralelos aos eixos: de A, anda-se na horizontal até o canto
    (x_B, y_A) e, de lá, na vertical até B. Um quadradinho marca o ângulo reto no
    canto. Esta função APENAS DESENHA os catetos: a distância de A até B é você quem
    calcula.

    Se os pontos estiverem na mesma horizontal (Δy = 0) ou na mesma vertical
    (Δx = 0), só o cateto que existe é desenhado, sem o quadradinho.

    Parâmetros:
        fig: a figura.
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y).
        rotulos: se True, escreve |Δx| = ... e |Δy| = ... no meio de cada cateto.

    Retorna:
        A mesma figura, com os catetos desenhados.

    Exemplo:
        >>> fig = desenhar_triangulo_das_diferencas(fig, (-3, -1), (3, 2))
    """
    xa, ya = _como_ponto_2d(a)
    xb, yb = _como_ponto_2d(b)
    delta_x, delta_y = xb - xa, yb - ya
    canto = (xb, ya)
    tem_cateto_x = abs(delta_x) > TOLERANCIA
    tem_cateto_y = abs(delta_y) > TOLERANCIA

    if tem_cateto_x:
        fig = desenhar_segmento(
            fig, (xa, ya), canto, cor=CORES["cateto_x"], espessura=3, tracejado=True
        )
        if rotulos:
            # O texto fica do lado de FORA do triângulo: abaixo do cateto se B está
            # acima de A, e acima se B está abaixo.
            posicao = "bottom center" if delta_y >= 0 else "top center"
            fig = _escrever(
                fig, ((xa + xb) / 2, ya), f"|Δx| = {_formatar_numero(abs(delta_x))}",
                CORES["cateto_x"], 13, posicao_do_texto=posicao,
            )
    if tem_cateto_y:
        fig = desenhar_segmento(
            fig, canto, (xb, yb), cor=CORES["cateto_y"], espessura=3, tracejado=True
        )
        if rotulos:
            # Do lado de fora: à direita do cateto se A está à esquerda de B.
            posicao = "middle right" if delta_x >= 0 else "middle left"
            fig = _escrever(
                fig, (xb, (ya + yb) / 2), f" |Δy| = {_formatar_numero(abs(delta_y))} ",
                CORES["cateto_y"], 13, posicao_do_texto=posicao,
            )
    if tem_cateto_x and tem_cateto_y:
        # O quadradinho do ângulo reto: sai do canto em direção a A (na horizontal) e
        # em direção a B (na vertical). O lado é pequeno, mas cabe nos catetos.
        lado = min(0.35, abs(delta_x) / 3, abs(delta_y) / 3)
        passo_x = -lado if delta_x > 0 else lado
        passo_y = lado if delta_y > 0 else -lado
        fig.add_trace(
            go.Scatter(
                x=[xb + passo_x, xb + passo_x, xb],
                y=[ya, ya + passo_y, ya + passo_y],
                mode="lines",
                line=dict(color=CORES["apoio"], width=1.5),
                hoverinfo="skip",
                showlegend=False,
            )
        )
    return fig


def adicionar_rotulo(
    fig: go.Figure,
    posicao: Ponto,
    texto: str,
    cor: str | None = None,
    tamanho: float = 14,
) -> go.Figure:
    """Escreve um texto solto no plano, centralizado na posição dada.

    Parâmetros:
        fig: a figura.
        posicao: onde o texto aparece, como (x, y).
        texto: o texto a escrever.
        cor: cor do texto. Se não for informada, usa CORES["texto"].
        tamanho: tamanho da fonte.

    Retorna:
        A mesma figura, com o texto.

    Exemplo:
        >>> fig = adicionar_rotulo(fig, (2, 5), "1º quadrante")
    """
    return _escrever(fig, posicao, texto, cor or CORES["texto"], tamanho)


def desenhar_circulo_de_alcance(
    fig: go.Figure,
    centro: Ponto,
    raio: float,
    cor: str | None = None,
    opacidade: float = 0.15,
) -> go.Figure:
    """Desenha um disco semitransparente com borda: a região de alcance de alguém.

    Hoje é um atalho para `desenhar_circunferencia` com `preenchido=True` (as
    equações da circunferência são estudadas no notebook 08).

    Parâmetros:
        fig: a figura.
        centro: o centro do disco, como (x, y).
        raio: o raio do disco (positivo).
        cor: cor da borda e do interior. Se não for informada, usa CORES["alcance"].
        opacidade: opacidade do interior, de 0 a 1 (a borda fica opaca).

    Retorna:
        A mesma figura, com o disco desenhado.

    Levanta:
        ValueError: se o raio não for positivo.

    Exemplo:
        >>> fig = desenhar_circulo_de_alcance(fig, (6, 4), 3)
    """
    return desenhar_circunferencia(
        fig, centro, raio, cor=cor or CORES["alcance"], espessura=2, preenchido=True,
        opacidade=opacidade, mostrar_centro=False, informar_ao_passar_o_mouse=False,
    )


def desenhar_circunferencia(
    fig: go.Figure,
    centro: Ponto,
    raio: float,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = False,
    preenchido: bool = False,
    opacidade: float = 0.15,
    mostrar_centro: bool = True,
    mostrar_equacao: bool = False,
    informar_ao_passar_o_mouse: bool = True,
) -> go.Figure:
    """Desenha a circunferência de centro e raio dados.

    O computador não sabe desenhar curvas: ele liga 200 pontos da circunferência com
    segmentos bem curtos. Os pontos vêm das equações paramétricas,
    x = x0 + r·cos t e y = y0 + r·sen t, estudadas no notebook 08. Desenhar a partir
    do centro e do raio NÃO é o conteúdo do notebook 08 (lá o conteúdo é deduzir e
    interpretar as equações); por isso esta função pode ser usada já nele.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        centro: o centro, como (x, y).
        raio: o raio (positivo).
        rotulo: nome da circunferência, por exemplo "λ" (opcional). Fica
            centralizado logo acima do ponto mais alto da circunferência.
        cor: cor da linha (e do interior). Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        preenchido: se True, pinta o círculo (o interior) de leve.
        opacidade: opacidade do interior, de 0 a 1 (só vale com preenchido=True).
        mostrar_centro: se True, marca o centro com um ponto pequeno (com as
            coordenadas ao passar o mouse).
        mostrar_equacao: se True, o rótulo inclui a equação reduzida, por exemplo
            "λ: (x − 2)² + (y + 1)² = 9".
        informar_ao_passar_o_mouse: se True, a equação reduzida aparece ao passar o
            mouse sobre a linha.

    Retorna:
        A mesma figura, com a circunferência desenhada.

    Levanta:
        ValueError: se o raio não for positivo.

    Exemplo:
        >>> fig = desenhar_circunferencia(fig, (2, -1), 3, rotulo="λ",
        ...                               mostrar_equacao=True)
    """
    if raio <= 0:
        raise ValueError("O raio de uma circunferência precisa ser positivo.")
    c = _como_ponto_2d(centro)
    cor = cor or CORES["reta"]
    equacao = texto_equacao_circunferencia_reduzida(c, raio)
    xs, ys = _pontos_da_circunferencia(c, raio, quantidade=200)
    fig.add_trace(
        go.Scatter(
            x=xs, y=ys,
            mode="lines",
            # "toself" pinta a região cercada pela própria linha: o círculo.
            fill="toself" if preenchido else None,
            fillcolor=_cor_transparente(cor, opacidade) if preenchido else None,
            line=dict(color=cor, width=espessura, dash="dash" if tracejado else "solid"),
            hovertemplate=(equacao + "<extra></extra>") if informar_ao_passar_o_mouse
            else None,
            hoverinfo=None if informar_ao_passar_o_mouse else "skip",
            showlegend=False,
        )
    )
    if mostrar_centro:
        fig = desenhar_ponto(fig, c, cor=cor, tamanho=6)
    texto = rotulo
    if mostrar_equacao:
        texto = f"{rotulo}: {equacao}" if rotulo else equacao
    if texto:
        # O texto fica centralizado logo acima do ponto mais alto da circunferência.
        fig = _escrever(fig, (c[0], c[1] + raio), texto, cor, 14,
                        posicao_do_texto="top center")
    return fig


def desenhar_elipse(
    fig: go.Figure,
    elipse: Elipse,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = False,
    preenchido: bool = False,
    opacidade: float = 0.15,
    mostrar_centro: bool = True,
    mostrar_equacao: bool = False,
    informar_ao_passar_o_mouse: bool = True,
) -> go.Figure:
    """Desenha a elipse de eixos paralelos aos eixos coordenados.

    Como na circunferência, o computador liga 300 pontos da elipse com segmentos bem
    curtos. Os pontos vêm das equações paramétricas, x = x0 + a·cos t e
    y = y0 + b·sen t (com a e b trocados quando o eixo maior é vertical), estudadas
    no notebook 11. Desenhar a partir de (centro, a, b, eixo) NÃO é o conteúdo do
    notebook 11; por isso esta função pode ser usada já nele.

    A função NÃO marca os focos: calculá-los é conteúdo do notebook 11. Desenhe-os
    com `desenhar_ponto`.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        elipse: a tupla (centro, a, b, eixo), com a >= b > 0 e eixo "x" ou "y".
        rotulo: nome da elipse, por exemplo "ε" (opcional). Fica centralizado logo
            acima do ponto mais alto da elipse.
        cor: cor da linha (e do interior). Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        preenchido: se True, pinta o interior de leve.
        opacidade: opacidade do interior, de 0 a 1 (só vale com preenchido=True).
        mostrar_centro: se True, marca o centro com um ponto pequeno (com as
            coordenadas ao passar o mouse).
        mostrar_equacao: se True, o rótulo inclui a equação reduzida, por exemplo
            "ε: x²/25 + y²/9 = 1".
        informar_ao_passar_o_mouse: se True, a equação reduzida aparece ao passar o
            mouse sobre a linha.

    Retorna:
        A mesma figura, com a elipse desenhada.

    Levanta:
        ValueError: se a ou b não forem positivos, se a < b ou se o eixo não for
            "x" nem "y".

    Exemplo:
        >>> fig = desenhar_elipse(fig, ((0, 0), 5, 3, "x"), rotulo="ε",
        ...                       mostrar_equacao=True)
    """
    centro, _, _, _ = _como_elipse(elipse)
    _, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    cor = cor or CORES["reta"]
    equacao = texto_equacao_elipse(elipse)
    xs, ys = _pontos_da_elipse(elipse, quantidade=300)
    fig.add_trace(
        go.Scatter(
            x=xs, y=ys,
            mode="lines",
            # "toself" pinta a região cercada pela própria linha: o interior da elipse.
            fill="toself" if preenchido else None,
            fillcolor=_cor_transparente(cor, opacidade) if preenchido else None,
            line=dict(color=cor, width=espessura, dash="dash" if tracejado else "solid"),
            hovertemplate=(equacao + "<extra></extra>") if informar_ao_passar_o_mouse
            else None,
            hoverinfo=None if informar_ao_passar_o_mouse else "skip",
            showlegend=False,
        )
    )
    if mostrar_centro:
        fig = desenhar_ponto(fig, centro, cor=cor, tamanho=6)
    texto = rotulo
    if mostrar_equacao:
        texto = f"{rotulo}: {equacao}" if rotulo else equacao
    if texto:
        # O texto fica centralizado logo acima do ponto mais alto da elipse.
        fig = _escrever(fig, (centro[0], centro[1] + vertical), texto, cor, 14,
                        posicao_do_texto="top center")
    return fig


def desenhar_hiperbole(
    fig: go.Figure,
    hiperbole: Hiperbole,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = False,
    mostrar_centro: bool = True,
    mostrar_equacao: bool = False,
) -> go.Figure:
    """Desenha os dois ramos da hipérbole de eixos paralelos aos eixos coordenados.

    A hipérbole não é fechada: os ramos vão até o infinito. Por isso cada ramo é
    desenhado só até a borda da janela da figura (lida dos intervalos usados em
    `criar_plano_cartesiano`). Cada ramo é uma linha separada, feita com centenas de
    pontos bem próximos.

    Os pontos vêm de uma parametrização com as funções hiperbólicas cosh e senh
    (cosseno e seno hiperbólicos), que você vai conhecer no módulo 11; no notebook 12
    você vê outra parametrização, com secante e tangente. Desenhar a partir de
    (centro, a, b, eixo) NÃO é o conteúdo do notebook 12; por isso esta função pode ser
    usada já nele.

    A função NÃO desenha os focos nem as assíntotas: calculá-los é conteúdo do
    notebook 12. Desenhe-os com `desenhar_ponto` e `desenhar_reta_da_equacao`.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        hiperbole: a tupla (centro, a, b, eixo), com a > 0, b > 0 e eixo "x" ou "y"
            (a direção do eixo real, o dos focos).
        rotulo: nome da hipérbole, por exemplo "H" (opcional). Fica ao lado do
            vértice do ramo da direita (ou do ramo de cima, com o eixo real vertical).
        cor: cor da linha. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        mostrar_centro: se True, marca o centro com um ponto pequeno (com as
            coordenadas ao passar o mouse).
        mostrar_equacao: se True, o rótulo inclui a equação reduzida, por exemplo
            "H: x²/16 − y²/9 = 1". A equação também aparece ao passar o mouse sobre
            os ramos.

    Retorna:
        A mesma figura, com os ramos desenhados (só os que aparecem na janela).

    Levanta:
        ValueError: se a ou b não forem positivos, se o eixo não for "x" nem "y", ou
            se a figura não tiver os intervalos dos eixos definidos.

    Exemplo:
        >>> fig = criar_plano_cartesiano(x_min=-10, x_max=10, y_min=-8, y_max=8)
        >>> fig = desenhar_hiperbole(fig, ((0, 0), 4, 3, "x"), rotulo="H",
        ...                          mostrar_equacao=True)
    """
    centro, a, _, eixo = _como_hiperbole(hiperbole)
    if fig.layout.xaxis.range is None or fig.layout.yaxis.range is None:
        raise ValueError(
            "A figura precisa ter os intervalos dos eixos definidos: crie-a com "
            "criar_plano_cartesiano."
        )
    x_min, x_max = fig.layout.xaxis.range
    y_min, y_max = fig.layout.yaxis.range
    cor = cor or CORES["reta"]
    equacao = texto_equacao_hiperbole(hiperbole)
    for xs, ys in _pontos_dos_ramos_da_hiperbole(hiperbole, x_min, x_max, y_min, y_max):
        fig.add_trace(
            go.Scatter(
                x=xs, y=ys,
                mode="lines",
                line=dict(color=cor, width=espessura,
                          dash="dash" if tracejado else "solid"),
                hovertemplate=equacao + "<extra></extra>",
                showlegend=False,
            )
        )
    if mostrar_centro:
        fig = desenhar_ponto(fig, centro, cor=cor, tamanho=6)
    texto = rotulo
    if mostrar_equacao:
        texto = f"{rotulo}: {equacao}" if rotulo else equacao
    if texto:
        # O texto fica ao lado do vértice do ramo da direita (ou de cima).
        if eixo == "x":
            fig = _escrever(fig, (centro[0] + a, centro[1]), "  " + texto, cor, 14,
                            posicao_do_texto="middle right")
        else:
            fig = _escrever(fig, (centro[0], centro[1] + a), texto, cor, 14,
                            posicao_do_texto="bottom center")
    return fig


def desenhar_parabola(
    fig: go.Figure,
    parabola: Parabola,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    tracejado: bool = False,
    mostrar_vertice: bool = True,
    mostrar_equacao: bool = False,
    trecho: tuple[float, float] | None = None,
) -> go.Figure:
    """Desenha a parábola de eixo paralelo a um dos eixos coordenados.

    A parábola não é fechada: ela vai até o infinito. Por isso é desenhada só até a
    borda da janela da figura (lida dos intervalos usados em
    `criar_plano_cartesiano`), com centenas de pontos bem próximos.

    Os pontos vêm das equações paramétricas x = x0 + t e y = y0 ± t²/(2p) (com x e y
    trocados de papel nas parábolas "deitadas"), que saem da equação reduzida
    estudada no notebook 13. Desenhar a partir de (vertice, p, abertura) NÃO é o
    conteúdo do notebook 13; por isso esta função pode ser usada já nele.

    A função NÃO desenha o foco nem a diretriz: calculá-los é conteúdo do notebook 13.
    Desenhe-os com `desenhar_ponto` e `desenhar_reta_da_equacao`.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        parabola: a tupla (vertice, p, abertura), com p > 0 e abertura "cima",
            "baixo", "direita" ou "esquerda".
        rotulo: nome da parábola, por exemplo "π" (opcional). Fica junto do vértice,
            do lado de fora da curva.
        cor: cor da linha. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        tracejado: se True, desenha a linha tracejada.
        mostrar_vertice: se True, marca o vértice com um ponto pequeno (com as
            coordenadas ao passar o mouse).
        mostrar_equacao: se True, o rótulo inclui a equação reduzida, por exemplo
            "π: x² = 8y". A equação também aparece ao passar o mouse sobre a curva.
        trecho: se dado, (t_min, t_max) desenha só um pedaço da curva: aquele em que a
            coordenada perpendicular ao eixo (o x, nas parábolas que abrem para cima
            ou para baixo; o y, nas deitadas) fica entre "vértice + t_min" e
            "vértice + t_max". Útil para desenhar o perfil de uma antena, que acaba
            na borda do prato.

    Retorna:
        A mesma figura, com a parábola desenhada (só a parte que aparece na janela).

    Levanta:
        ValueError: se p não for positivo, se a abertura não for válida, ou se a
            figura não tiver os intervalos dos eixos definidos.

    Exemplo:
        >>> fig = criar_plano_cartesiano(x_min=-8, x_max=8, y_min=-4, y_max=10)
        >>> fig = desenhar_parabola(fig, ((0, 0), 4, "cima"), rotulo="π",
        ...                         mostrar_equacao=True)
    """
    vertice, _, abertura = _como_parabola(parabola)
    if fig.layout.xaxis.range is None or fig.layout.yaxis.range is None:
        raise ValueError(
            "A figura precisa ter os intervalos dos eixos definidos: crie-a com "
            "criar_plano_cartesiano."
        )
    x_min, x_max = fig.layout.xaxis.range
    y_min, y_max = fig.layout.yaxis.range
    cor = cor or CORES["reta"]
    equacao = texto_equacao_parabola(parabola)
    pontos = _pontos_da_parabola(parabola, x_min, x_max, y_min, y_max, trecho=trecho)
    if pontos is not None:
        xs, ys = pontos
        fig.add_trace(
            go.Scatter(
                x=xs, y=ys,
                mode="lines",
                line=dict(color=cor, width=espessura,
                          dash="dash" if tracejado else "solid"),
                hovertemplate=equacao + "<extra></extra>",
                showlegend=False,
            )
        )
    if mostrar_vertice:
        fig = desenhar_ponto(fig, vertice, cor=cor, tamanho=6)
    texto = rotulo
    if mostrar_equacao:
        texto = f"{rotulo}: {equacao}" if rotulo else equacao
    if texto:
        # O texto fica junto do vértice, do lado de FORA da curva (o lado oposto ao
        # da abertura), para não ficar em cima dos braços da parábola.
        posicoes = {"cima": ("bottom center", ""), "baixo": ("top center", ""),
                    "direita": ("middle left", "  "), "esquerda": ("middle right", "  ")}
        posicao, espaco = posicoes[abertura]
        texto = texto + espaco if abertura == "direita" else espaco + texto
        fig = _escrever(fig, vertice, texto, cor, 14, posicao_do_texto=posicao)
    return fig


def desenhar_conica_geral(
    fig: go.Figure,
    coeficientes: Conica,
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 2,
    resolucao: int = 400,
) -> go.Figure:
    """Desenha os pontos com Ax² + Bxy + Cy² + Dx + Ey + F = 0 dentro da janela.

    Desenha a curva sem saber o que ela é: é como o computador "enxerga" uma equação.
    Funciona para qualquer cônica, inclusive degenerada (um ponto isolado pode não
    aparecer, e um conjunto vazio não desenha nada).

    Como funciona: o lado esquerdo da equação é calculado numa grade de
    `resolucao × resolucao` pontos que cobre a janela (como a grade de pontos do
    notebook 07). Onde ele é positivo, o ponto está "de um lado" da curva; onde é
    negativo, "do outro". A curva é a fronteira entre os dois lados: a **curva de
    nível zero**, que o Plotly traça com um gráfico de contorno (`go.Contour`).
    Por isso, onde o lado esquerdo vale zero sem trocar de sinal (um ponto isolado,
    como em x² + y² = 0, ou uma reta dupla, como em (x − 3)² = 0), a curva pode não
    aparecer.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        coeficientes: a tupla (A, B, C, D, E, F).
        rotulo: texto escrito logo acima do ponto mais alto da curva (opcional).
        cor: cor da linha. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        resolucao: quantos pontos a grade tem em cada direção (mais pontos, curva
            mais lisa e desenho mais lento).

    Retorna:
        A mesma figura, com a curva desenhada (só a parte que aparece na janela).

    Levanta:
        ValueError: se A = B = C = 0 (a equação não é de uma cônica), ou se a figura
            não tiver os intervalos dos eixos definidos.

    Exemplo:
        >>> fig = criar_plano_cartesiano(x_min=-6, x_max=6, y_min=-6, y_max=6)
        >>> fig = desenhar_conica_geral(fig, (0, 1, 0, 0, 0, -1), rotulo="xy = 1")
    """
    A, B, C, D, E, F = _como_conica(coeficientes)
    if fig.layout.xaxis.range is None or fig.layout.yaxis.range is None:
        raise ValueError(
            "A figura precisa ter os intervalos dos eixos definidos: crie-a com "
            "criar_plano_cartesiano."
        )
    x_min, x_max = fig.layout.xaxis.range
    y_min, y_max = fig.layout.yaxis.range
    cor = cor or CORES["reta"]
    xs = np.linspace(x_min, x_max, resolucao)
    ys = np.linspace(y_min, y_max, resolucao)
    # meshgrid monta a grade: X[i, j] = xs[j] e Y[i, j] = ys[i] (a linha i é a altura).
    X, Y = np.meshgrid(xs, ys)
    valores = A * X**2 + B * X * Y + C * Y**2 + D * X + E * Y + F
    fig.add_trace(
        go.Contour(
            x=xs, y=ys, z=_valores_compactos(valores),
            # Um único contorno, no nível 0, sem pintar as regiões entre os níveis.
            contours=dict(start=0, end=0, size=1, coloring="none"),
            line=dict(color=cor, width=espessura),
            showscale=False,
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulo:
        # Procuramos, em cada coluna da grade, onde o valor troca de sinal entre uma
        # linha e a de cima: ali a curva passa. O rótulo fica acima do ponto mais alto.
        troca = np.sign(valores[:-1, :]) * np.sign(valores[1:, :]) <= 0
        linhas, _ = np.nonzero(troca)
        if len(linhas) > 0:
            i = linhas.max()
            j = np.nonzero(troca[i])[0][0]
            fig = _escrever(fig, (xs[j], ys[i]), rotulo, cor, 14,
                            posicao_do_texto="top center")
    return fig


def desenhar_eixos_girados(
    fig: go.Figure,
    origem: Ponto = (0, 0),
    angulo: float = 0,
    comprimento: float | None = None,
    rotulos: tuple[str, str] = ("x'", "y'"),
    cor: str | None = None,
) -> go.Figure:
    """Desenha um novo par de eixos, transladado para `origem` e girado de `angulo`.

    O primeiro eixo (x') faz o ângulo `angulo` (em graus, no sentido anti-horário) com
    o eixo x; o segundo (y') é perpendicular a ele. Cada eixo tem uma seta na ponta
    positiva e o rótulo junto dela. A função só DESENHA: ela não muda nenhuma
    coordenada nem nenhuma equação (isso é conteúdo do notebook 14).

    As direções dos eixos novos são os versores (cos θ, sen θ) e (−sen θ, cos θ),
    como no ciclo trigonométrico (módulo 05) e nos versores do notebook 03.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        origem: a nova origem O', como (x, y).
        angulo: o ângulo θ entre o eixo x e o eixo x', em graus.
        comprimento: até onde cada eixo vai, a partir da origem, para cada lado. Com
            None (o padrão), os eixos atravessam toda a janela.
        rotulos: os nomes dos dois eixos novos.
        cor: cor dos eixos. Se não for informada, usa CORES["destaque"] (diferente da
            cor dos eixos originais).

    Retorna:
        A mesma figura, com os eixos desenhados (um eixo que passa fora da janela não
        aparece).

    Levanta:
        ValueError: se comprimento=None e a figura não tiver os intervalos dos eixos
            definidos, ou se o comprimento não for positivo.

    Exemplo:
        >>> fig = desenhar_eixos_girados(fig, origem=(2, 1), angulo=36.87)
    """
    o = _como_ponto_2d(origem)
    cor = cor or CORES["destaque"]
    if comprimento is not None and comprimento <= 0:
        raise ValueError("O comprimento dos eixos precisa ser positivo.")
    if comprimento is None:
        if fig.layout.xaxis.range is None or fig.layout.yaxis.range is None:
            raise ValueError(
                "A figura precisa ter os intervalos dos eixos definidos: crie-a com "
                "criar_plano_cartesiano (ou informe o comprimento)."
            )
        x_min, x_max = fig.layout.xaxis.range
        y_min, y_max = fig.layout.yaxis.range
    # As conversões de graus para radianos: o math trabalha em radianos.
    t = math.radians(angulo)
    u = np.array([math.cos(t), math.sin(t)])     # direção do eixo x'
    v = np.array([-math.sin(t), math.cos(t)])    # direção do eixo y' (u girado de 90°)
    for direcao, lado, rotulo in ((u, v, rotulos[0]), (v, -u, rotulos[1])):
        if comprimento is None:
            pedaco = _recortar_reta_na_janela(o, o + direcao, x_min, x_max, y_min, y_max)
            if pedaco is None:
                continue   # este eixo passa fora da janela
            inicio, fim = pedaco
            if np.dot(fim - inicio, direcao) < 0:
                inicio, fim = fim, inicio   # o "fim" é a ponta positiva do eixo
            # Encolhemos 3% em cada ponta, para a seta e o rótulo caberem na janela.
            inicio, fim = inicio + 0.03 * (fim - inicio), fim - 0.03 * (fim - inicio)
        else:
            inicio, fim = o - comprimento * direcao, o + comprimento * direcao
        if np.linalg.norm(fim - inicio) < TOLERANCIA:
            continue
        fig.add_trace(
            go.Scatter(
                x=[inicio[0], fim[0]], y=[inicio[1], fim[1]],
                mode="lines",
                line=dict(color=cor, width=2),
                hoverinfo="skip",
                showlegend=False,
            )
        )
        # A seta: só a ponta, com uma "cauda" bem curta sobre o próprio eixo.
        fig = desenhar_seta(fig, fim - 0.04 * (fim - inicio), fim, cor=cor, espessura=2)
        # O rótulo fica junto da ponta, empurrado para o lado indicado por "lado": o do
        # x' vai para o lado do y' positivo; o do y', para o lado do x' negativo.
        fig = _escrever(fig, fim, rotulo, cor, 15,
                        posicao_do_texto=_posicao_do_texto(lado[0], lado[1]))
    return fig


def desenhar_vetor(
    fig: go.Figure,
    vetor: Ponto,
    origem: Ponto = (0, 0),
    rotulo: str | None = None,
    cor: str | None = None,
    espessura: float = 3,
    mostrar_coordenadas: bool = False,
) -> go.Figure:
    """Desenha um vetor como uma seta que começa em `origem` e termina em
    `origem + vetor`.

    Lembre: um vetor é um deslocamento, não um lugar. O MESMO vetor pode ser
    desenhado a partir de qualquer origem; mudar a origem só muda onde a seta
    aparece, não o vetor.

    Ao passar o mouse sobre a ponta da seta, a figura mostra o vetor e os pontos de
    início e de chegada. O vetor nulo, que "não aponta para lugar nenhum", aparece
    como uma pequena bolinha vazada na origem, sem seta.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        vetor: as coordenadas do vetor, como (x, y).
        origem: o ponto de onde a seta sai. O padrão é a origem (0, 0).
        rotulo: nome do vetor, por exemplo "u" (opcional). Fica perto do meio da
            seta, do lado esquerdo de quem anda no sentido dela.
        cor: cor da seta e do rótulo. Se não for informada, usa CORES["reta"].
        espessura: espessura da linha.
        mostrar_coordenadas: se True (e com rótulo), escreve "u = (3, 1)" em vez
            de só "u".

    Retorna:
        A mesma figura, com o vetor desenhado.

    Exemplo:
        >>> fig = desenhar_vetor(fig, (3, 1), rotulo="u", mostrar_coordenadas=True)
        >>> fig = desenhar_vetor(fig, (3, 1), origem=(-4, 2))   # o mesmo vetor
    """
    v = _como_ponto_2d(vetor)
    inicio = _como_ponto_2d(origem)
    fim = inicio + v
    cor = cor or CORES["reta"]
    # Texto do vetor: "u = (3, 1)", ou só "(3, 1)" se ele não tiver nome.
    coordenadas = _formatar_ponto(None, v)
    texto_completo = f"{rotulo} = {coordenadas}" if rotulo else coordenadas
    texto = texto_completo if mostrar_coordenadas else rotulo
    passar_o_mouse = (
        f"{texto_completo}<br>de {_formatar_ponto(None, inicio)} "
        f"até {_formatar_ponto(None, fim)}<extra></extra>"
    )

    if _eh_nulo(v):
        # Vetor nulo: não há seta. Uma bolinha vazada marca onde ele "está".
        fig.add_trace(
            go.Scatter(
                x=[inicio[0]], y=[inicio[1]],
                mode="markers+text" if texto else "markers",
                marker=dict(size=10, color=cor, symbol="circle-open",
                            line=dict(width=2, color=cor)),
                text=[texto] if texto else None,
                textposition="top right",
                textfont=dict(color=cor, size=14),
                hovertemplate=passar_o_mouse,
                cliponaxis=False,
                showlegend=False,
            )
        )
        return fig

    fig = desenhar_seta(fig, inicio, fim, cor=cor, espessura=espessura)
    # Um marcador invisível na ponta, só para mostrar as coordenadas ao passar o
    # mouse (as setas do Plotly não têm essa informação).
    fig.add_trace(
        go.Scatter(
            x=[fim[0]], y=[fim[1]],
            mode="markers",
            marker=dict(size=12, color=cor, opacity=0),
            hovertemplate=passar_o_mouse,
            showlegend=False,
        )
    )
    if texto:
        # O rótulo vai para o meio da seta, empurrado para a ESQUERDA de quem anda no
        # sentido dela. A esquerda de uma direção (a, b) é a direção (−b, a): a mesma
        # seta girada 90° no sentido anti-horário.
        meio = (inicio + fim) / 2
        esquerda = np.array([-v[1], v[0]])
        fig = _escrever(
            fig, meio, texto, cor, 14,
            posicao_do_texto=_posicao_do_texto(esquerda[0], esquerda[1]),
        )
    return fig


def desenhar_angulo(
    fig: go.Figure,
    vertice: Ponto,
    direcao1: Ponto,
    direcao2: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
    raio: float = 0.6,
) -> go.Figure:
    """Desenha o arco que marca o ângulo entre duas direções que saem de um vértice.

    O arco é um pedaço de circunferência com centro no vértice e vai da direção 1
    até a direção 2 pelo caminho MENOR (um ângulo entre 0° e 180°). As direções são
    vetores, não pontos: para o ângulo do triângulo ABC no vértice A, use as
    direções B − A e C − A.

    A conta do ângulo entre dois vetores é estudada no notebook 03. Aqui ela só serve
    para desenhar o arco; o valor do ângulo deve ser calculado no notebook e passado
    no rótulo.

    Parâmetros:
        fig: a figura.
        vertice: o vértice do ângulo, como (x, y).
        direcao1: o vetor da primeira direção, como (x, y).
        direcao2: o vetor da segunda direção, como (x, y).
        rotulo: texto escrito do lado de fora do arco, no meio dele, por exemplo "θ"
            ou "45°" (opcional).
        cor: cor do arco e do rótulo. Se não for informada, usa CORES["destaque"].
        raio: raio do arco.

    Retorna:
        A mesma figura, com o arco desenhado. Se uma das direções for o vetor nulo,
        não há ângulo e a figura volta sem mudanças.

    Exemplo:
        >>> fig = desenhar_angulo(fig, (0, 0), (3, 1), (1, 2), rotulo="45°")
    """
    v = _como_ponto_2d(vertice)
    d1, d2 = _como_ponto_2d(direcao1), _como_ponto_2d(direcao2)
    if _eh_nulo(d1) or _eh_nulo(d2):
        return fig
    cor = cor or CORES["destaque"]

    # Ângulos (em radianos) das duas direções com o eixo x, e a diferença entre
    # eles trazida para o intervalo (−π, π]: assim o arco segue o caminho menor.
    inicio = _angulo_da_direcao(d1)
    diferenca = _angulo_da_direcao(d2) - inicio
    while diferenca <= -math.pi:
        diferenca += 2 * math.pi
    while diferenca > math.pi:
        diferenca -= 2 * math.pi

    # 40 pontos do arco. Cada ponto é (vx + r·cos t, vy + r·sen t), como no ciclo
    # trigonométrico do módulo 05.
    angulos = np.linspace(inicio, inicio + diferenca, 40)
    fig.add_trace(
        go.Scatter(
            x=v[0] + raio * np.cos(angulos), y=v[1] + raio * np.sin(angulos),
            mode="lines",
            line=dict(color=cor, width=2.5),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    if rotulo:
        # O rótulo fica na metade do arco, um pouco do lado de fora dele.
        meio = inicio + diferenca / 2
        posicao = v + 1.6 * raio * np.array([math.cos(meio), math.sin(meio)])
        fig = _escrever(fig, posicao, rotulo, cor, 13)
    return fig


def desenhar_angulo_reto(
    fig: go.Figure,
    vertice: Ponto,
    direcao1: Ponto,
    direcao2: Ponto,
    tamanho: float = 0.35,
    cor: str | None = None,
) -> go.Figure:
    """Desenha o quadradinho que marca um ângulo reto entre duas direções.

    Atenção: a função NÃO verifica se o ângulo é reto. Quem decide quando usar a
    marca é o notebook (por exemplo, depois de conferir que um produto escalar é
    zero).

    Parâmetros:
        fig: a figura.
        vertice: o canto do ângulo, como (x, y).
        direcao1: o vetor da primeira direção, como (x, y).
        direcao2: o vetor da segunda direção, como (x, y).
        tamanho: o lado do quadradinho.
        cor: cor da marca. Se não for informada, usa CORES["apoio"].

    Retorna:
        A mesma figura, com a marca. Se uma das direções for o vetor nulo, a figura
        volta sem mudanças.

    Exemplo:
        >>> fig = desenhar_angulo_reto(fig, (0, 0), (2, 1), (-1, 2))
    """
    v = _como_ponto_2d(vertice)
    d1, d2 = _como_ponto_2d(direcao1), _como_ponto_2d(direcao2)
    if _eh_nulo(d1) or _eh_nulo(d2):
        return fig
    # Direções de comprimento 1 (o "versor" do notebook 03), multiplicadas pelo
    # tamanho do quadradinho.
    passo1 = tamanho * d1 / math.hypot(d1[0], d1[1])
    passo2 = tamanho * d2 / math.hypot(d2[0], d2[1])
    cantos = [v + passo1, v + passo1 + passo2, v + passo2]
    fig.add_trace(
        go.Scatter(
            x=[c[0] for c in cantos], y=[c[1] for c in cantos],
            mode="lines",
            line=dict(color=cor or CORES["apoio"], width=1.8),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    return fig


def desenhar_paralelogramo_dos_vetores(
    fig: go.Figure,
    u: Ponto,
    v: Ponto,
    origem: Ponto = (0, 0),
    cor: str | None = None,
    opacidade: float = 0.15,
    tracejado: bool = True,
) -> go.Figure:
    """Desenha o paralelogramo que tem os vetores u e v como lados.

    Os vértices são origem, origem + u, origem + u + v e origem + v. O interior é
    pintado de leve e os dois lados "de cima" (os que não são as próprias setas de u
    e v) são desenhados como linhas. Esta função NÃO desenha as setas de u e v: use
    `desenhar_vetor` para elas.

    Parâmetros:
        fig: a figura.
        u: o primeiro vetor, como (x, y).
        v: o segundo vetor, como (x, y).
        origem: o ponto de onde u e v saem. O padrão é (0, 0).
        cor: cor do interior e dos lados. Se não for informada, usa
            CORES["plano_secundario"].
        opacidade: opacidade do interior, de 0 a 1.
        tracejado: se True (o padrão), os dois lados de cima ficam tracejados.

    Retorna:
        A mesma figura, com o paralelogramo desenhado.

    Exemplo:
        >>> fig = desenhar_paralelogramo_dos_vetores(fig, (3, 1), (1, 2))
    """
    o = _como_ponto_2d(origem)
    pu, pv = o + _como_ponto_2d(u), o + _como_ponto_2d(v)
    oposto = pu + pv - o     # o vértice origem + u + v
    cor = cor or CORES["plano_secundario"]
    # O interior: um polígono sem contorno (os lados vêm a seguir).
    fig.add_trace(
        go.Scatter(
            x=[o[0], pu[0], oposto[0], pv[0], o[0]],
            y=[o[1], pu[1], oposto[1], pv[1], o[1]],
            mode="lines",
            fill="toself",
            fillcolor=_cor_transparente(cor, opacidade),
            line=dict(width=0, color=cor),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    # Os dois lados de cima: a cópia de v que sai da ponta de u e a cópia de u que
    # sai da ponta de v.
    for inicio in (pu, pv):
        fig = desenhar_segmento(
            fig, inicio, oposto, cor=cor, espessura=1.5, tracejado=tracejado
        )
    return fig


def desenhar_distancia(
    fig: go.Figure,
    p: Ponto,
    pe: Ponto,
    rotulo: str | None = None,
    cor: str | None = None,
) -> go.Figure:
    """Desenha a "cota" da distância de um ponto P até uma reta: o segmento tracejado
    de P até o pé da perpendicular, com um rótulo no meio e o pé marcado.

    Atenção: esta função NÃO calcula nada. Quem calcula o pé da perpendicular (e a
    distância escrita no rótulo) é o notebook. O ângulo reto no pé também não é
    desenhado aqui: use `desenhar_angulo_reto` depois de conferir que o segmento é
    mesmo perpendicular à reta.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        p: o ponto P, como (x, y).
        pe: o pé da perpendicular, já calculado, como (x, y).
        rotulo: texto escrito no meio do segmento, por exemplo "d = 9" (opcional).
        cor: cor do segmento, do rótulo e do pé. Se não for informada, usa
            CORES["destaque"].

    Retorna:
        A mesma figura, com a cota desenhada. Se P e o pé forem o mesmo ponto (P está
        na reta, distância zero), só o pé é marcado.

    Exemplo:
        >>> fig = desenhar_distancia(fig, (7, 9), (1.6, 1.8), rotulo="d = 9")
    """
    inicio, fim = _como_ponto_2d(p), _como_ponto_2d(pe)
    cor = cor or CORES["destaque"]
    if not _eh_nulo(fim - inicio):
        fig = desenhar_segmento(
            fig, inicio, fim, rotulo=rotulo, cor=cor, espessura=2.5, tracejado=True
        )
    # O pé ganha um marcador menor que o dos pontos comuns. Ao passar o mouse, ele
    # mostra as coordenadas do pé, para conferir a conta no gráfico.
    return desenhar_ponto(fig, fim, cor=cor, tamanho=6)


def desenhar_mascara(
    fig: go.Figure,
    xs: Sequence[float] | np.ndarray,
    ys: Sequence[float] | np.ndarray,
    mascara: np.ndarray,
    cor: str | None = None,
    opacidade: float = 0.25,
) -> go.Figure:
    """Pinta, numa grade de pontos, os pontos que "passaram num teste".

    Imagine o plano coberto por uma grade fina de pontos. Para cada ponto, alguém
    (o notebook) decide True ou False: por exemplo, "este ponto satisfaz a
    inequação?". Esta função só PINTA os pontos True com uma cor semitransparente;
    os pontos False ficam sem cor. Ela não decide nada: quem calcula a máscara é
    você.

    Cada ponto da grade vira um pequeno retângulo colorido, e a pintura é colocada
    ATRÁS dos outros desenhos da figura, para não cobrir pontos, retas e rótulos.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        xs: as abscissas da grade, em ordem crescente (um vetor de números).
        ys: as ordenadas da grade, em ordem crescente.
        mascara: uma matriz de True/False com len(ys) linhas e len(xs) colunas.
            mascara[i][j] diz se o ponto (xs[j], ys[i]) passou no teste (as LINHAS
            correspondem aos y, como em `np.meshgrid(xs, ys)`).
        cor: cor da pintura. Se não for informada, usa CORES["plano"].
        opacidade: opacidade da pintura, de 0 a 1.

    Retorna:
        A mesma figura, com os pontos True pintados.

    Levanta:
        ValueError: se o formato da máscara não combinar com os tamanhos de xs e ys.

    Exemplo:
        >>> xs = np.linspace(-6, 6, 121)
        >>> ys = np.linspace(-6, 6, 121)
        >>> X, Y = np.meshgrid(xs, ys)
        >>> fig = desenhar_mascara(fig, xs, ys, X + 2 * Y - 4 <= 0)
    """
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    mascara = np.asarray(mascara, dtype=bool)
    if mascara.shape != (len(ys), len(xs)):
        raise ValueError(
            f"A máscara precisa ter {len(ys)} linhas (uma para cada y) e {len(xs)} "
            f"colunas (uma para cada x), mas tem o formato {mascara.shape}."
        )
    cor = cor or CORES["plano"]
    # Um "mapa de calor" pinta cada ponto da grade com uma cor que depende de um
    # número. Aqui o número é 0 (False) ou 1 (True): o 0 vira transparente e o 1 vira
    # a cor escolhida.
    fig.add_trace(
        go.Heatmap(
            x=xs, y=ys, z=mascara.astype(int),
            zmin=0, zmax=1,
            colorscale=[[0, "rgba(0, 0, 0, 0)"], [1, _cor_transparente(cor, opacidade)]],
            showscale=False,
            hoverinfo="skip",
        )
    )
    # O Plotly desenha os elementos na ordem em que aparecem na lista: o último por
    # cima. Movemos a pintura para o começo da lista, para ela ficar atrás de tudo.
    fig.data = (fig.data[-1],) + fig.data[:-1]
    return fig


def desenhar_fronteira(
    fig: go.Figure,
    reta: Reta,
    estrita: bool = False,
    rotulo: str | None = None,
    cor: str | None = None,
    mostrar_equacao: bool = False,
    espessura: float = 2.5,
) -> go.Figure:
    """Desenha a reta de fronteira de um semiplano: contínua ou tracejada.

    É a reta ax + by + c = 0 de uma inequação. A convenção é a mesma das bolinhas
    cheias e vazias na reta numérica:
    - desigualdade com igualdade (≤ ou ≥): a reta FAZ parte da solução, e a linha é
      contínua (estrita=False);
    - desigualdade estrita (< ou >): a reta NÃO faz parte da solução, e a linha é
      tracejada (estrita=True).

    Por dentro, chama `desenhar_reta_da_equacao`. Pode ser usada já no notebook 07.

    Parâmetros:
        fig: a figura (criada com `criar_plano_cartesiano`).
        reta: a tupla (a, b, c) da fronteira, com a e b não ambos nulos.
        estrita: True para "<" ou ">" (tracejada); False para "<=" ou ">=" (contínua).
        rotulo: nome da fronteira, por exemplo "latas" (opcional).
        cor: cor da reta. Se não for informada, usa CORES["reta"].
        mostrar_equacao: se True, o texto perto da borda inclui a equação geral.
        espessura: espessura da linha.

    Retorna:
        A mesma figura, com a fronteira desenhada.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> fig = desenhar_fronteira(fig, (1, 2, -16), rotulo="horas")
        >>> fig = desenhar_fronteira(fig, (3, 4, -22), estrita=True)
    """
    return desenhar_reta_da_equacao(
        fig, reta, rotulo=rotulo, cor=cor, espessura=espessura, tracejado=estrita,
        mostrar_equacao=mostrar_equacao,
    )


# --- Textos de equações ---
# Estas funções só ESCREVEM equações de um jeito limpo (sem "+ −", sem "1x", sem
# "0y"). Elas não fazem nenhuma conta de geometria: podem ser usadas em qualquer
# notebook a partir do 04, inclusive nele.
def texto_equacao_geral(a: float, b: float, c: float, casas: int = 2) -> str:
    """Escreve a equação geral ax + by + c = 0 em texto limpo.

    A função NÃO simplifica a equação: ela não divide por fatores comuns nem troca
    os sinais. Ela só escreve o que recebe. Por exemplo, (6, -8, 20) vira
    "6x − 8y + 20 = 0", e não "3x − 4y + 10 = 0".

    Parâmetros:
        a: o coeficiente de x.
        b: o coeficiente de y.
        c: o termo independente.
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> texto_equacao_geral(3, -4, 10)
        '3x − 4y + 10 = 0'
        >>> texto_equacao_geral(0.5, 1.25, -3)
        '0,5x + 1,25y − 3 = 0'
    """
    if abs(a) < TOLERANCIA and abs(b) < TOLERANCIA:
        raise ValueError("Com a = 0 e b = 0, a equação não representa uma reta.")
    return f"{_juntar_termos([(a, 'x'), (b, 'y'), (c, '')], casas)} = 0"


def texto_equacao_reduzida(m: float, q: float, casas: int = 2) -> str:
    """Escreve a equação reduzida y = mx + q em texto limpo.

    Parâmetros:
        m: o coeficiente angular.
        q: o coeficiente linear (onde a reta corta o eixo y).
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Exemplo:
        >>> texto_equacao_reduzida(2, -1)
        'y = 2x − 1'
        >>> texto_equacao_reduzida(0, 3)
        'y = 3'
    """
    return f"y = {_juntar_termos([(m, 'x'), (q, '')], casas)}"


def texto_equacao_vertical(k: float, casas: int = 2) -> str:
    """Escreve a equação x = k de uma reta vertical em texto limpo.

    Parâmetros:
        k: a abscissa de todos os pontos da reta.
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, por exemplo "x = −1,5".

    Exemplo:
        >>> texto_equacao_vertical(3)
        'x = 3'
    """
    return f"x = {_juntar_termos([(k, '')], casas)}"


def _texto_quadrado_da_diferenca(variavel: str, valor: float, casas: int) -> str:
    """Escreve (variavel − valor)² de um jeito limpo: "(x − 2)²", "(y + 1)²" ou "x²".

    Usada pelos textos das equações reduzidas da circunferência e da elipse.
    """
    numero = _formatar_valor_absoluto(valor, casas)
    if numero == "0":
        return f"{variavel}²"   # centro com essa coordenada zero: sobra só x² (ou y²)
    # x − (−3) vira x + 3: o sinal do número entra trocado.
    sinal = "+" if valor < 0 else _MENOS
    return f"({variavel} {sinal} {numero})²"


def texto_equacao_circunferencia_reduzida(
    centro: Ponto, raio: float, casas: int = 2
) -> str:
    """Escreve a equação reduzida (x − x0)² + (y − y0)² = r² em texto limpo.

    A função só ESCREVE a equação a partir de números já conhecidos (o centro e o
    raio); ela não faz nenhuma conta de geometria e pode ser usada já no notebook 08.
    O lado direito é r², com até `casas` casas decimais: com raio √10, aparece "= 10".

    Parâmetros:
        centro: o centro (x0, y0).
        raio: o raio (positivo).
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se o raio não for positivo.

    Exemplo:
        >>> texto_equacao_circunferencia_reduzida((2, -1), 3)
        '(x − 2)² + (y + 1)² = 9'
        >>> texto_equacao_circunferencia_reduzida((0, 0), 5)
        'x² + y² = 25'
    """
    if raio <= 0:
        raise ValueError("O raio de uma circunferência precisa ser positivo.")
    x0, y0 = _como_ponto_2d(centro)
    parte_x = _texto_quadrado_da_diferenca("x", x0, casas)
    parte_y = _texto_quadrado_da_diferenca("y", y0, casas)
    return f"{parte_x} + {parte_y} = {_formatar_valor_absoluto(raio**2, casas)}"


def texto_equacao_circunferencia_geral(
    D: float, E: float, F: float, casas: int = 2
) -> str:
    """Escreve a equação geral x² + y² + Dx + Ey + F = 0 em texto limpo.

    Como as outras funções de texto, ela só escreve o que recebe: não confere se a
    equação representa mesmo uma circunferência.

    Parâmetros:
        D: o coeficiente de x.
        E: o coeficiente de y.
        F: o termo independente.
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Exemplo:
        >>> texto_equacao_circunferencia_geral(-4, 2, -4)
        'x² + y² − 4x + 2y − 4 = 0'
    """
    termos = [(1, "x²"), (1, "y²"), (D, "x"), (E, "y"), (F, "")]
    return f"{_juntar_termos(termos, casas)} = 0"


def texto_equacao_elipse(elipse: Elipse, casas: int = 2) -> str:
    """Escreve a equação reduzida da elipse em texto limpo.

    A função só ESCREVE a equação a partir de números já conhecidos (o centro e os
    semieixos); ela não faz nenhuma conta de geometria e pode ser usada já no notebook
    11. Os denominadores são os QUADRADOS dos semieixos: o a² fica embaixo da
    variável do eixo maior.

    Parâmetros:
        elipse: a tupla (centro, a, b, eixo), com a >= b > 0 e eixo "x" ou "y".
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se a ou b não forem positivos, se a < b ou se o eixo não for
            "x" nem "y".

    Exemplo:
        >>> texto_equacao_elipse(((0, 0), 5, 3, "x"))
        'x²/25 + y²/9 = 1'
        >>> texto_equacao_elipse(((2, -1), 5, 3, "x"))
        '(x − 2)²/25 + (y + 1)²/9 = 1'
    """
    centro, _, _, _ = _como_elipse(elipse)
    horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    parte_x = _texto_quadrado_da_diferenca("x", centro[0], casas)
    parte_y = _texto_quadrado_da_diferenca("y", centro[1], casas)
    denominador_x = _formatar_valor_absoluto(horizontal**2, casas)
    denominador_y = _formatar_valor_absoluto(vertical**2, casas)
    return f"{parte_x}/{denominador_x} + {parte_y}/{denominador_y} = 1"


def texto_equacao_hiperbole(hiperbole: Hiperbole, casas: int = 2) -> str:
    """Escreve a equação reduzida da hipérbole em texto limpo.

    A função só ESCREVE a equação a partir de números já conhecidos (o centro e os
    semieixos); ela não faz nenhuma conta de geometria e pode ser usada já no notebook
    12. O termo POSITIVO é o da variável do eixo real, com a² embaixo dele; o termo
    negativo tem b² embaixo.

    Parâmetros:
        hiperbole: a tupla (centro, a, b, eixo), com a > 0, b > 0 e eixo "x" ou "y".
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se a ou b não forem positivos ou se o eixo não for "x" nem "y".

    Exemplo:
        >>> texto_equacao_hiperbole(((0, 0), 4, 3, "x"))
        'x²/16 − y²/9 = 1'
        >>> texto_equacao_hiperbole(((0, 0), 3, 4, "y"))
        'y²/9 − x²/16 = 1'
    """
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    parte_x = _texto_quadrado_da_diferenca("x", centro[0], casas)
    parte_y = _texto_quadrado_da_diferenca("y", centro[1], casas)
    denominador_a = _formatar_valor_absoluto(a**2, casas)
    denominador_b = _formatar_valor_absoluto(b**2, casas)
    if eixo == "x":
        return f"{parte_x}/{denominador_a} {_MENOS} {parte_y}/{denominador_b} = 1"
    return f"{parte_y}/{denominador_a} {_MENOS} {parte_x}/{denominador_b} = 1"


def _texto_diferenca(variavel: str, valor: float, casas: int) -> str:
    """Escreve (variavel − valor) de um jeito limpo: "(y − 1)", "(x + 3)" ou "y".

    Usada pelo texto da equação reduzida da parábola (o lado do 1º grau).
    """
    numero = _formatar_valor_absoluto(valor, casas)
    if numero == "0":
        return variavel   # vértice com essa coordenada zero: sobra só o y (ou o x)
    sinal = "+" if valor < 0 else _MENOS
    return f"({variavel} {sinal} {numero})"


def texto_equacao_parabola(parabola: Parabola, casas: int = 2) -> str:
    """Escreve a equação reduzida da parábola em texto limpo.

    A função só ESCREVE a equação a partir de números já conhecidos (o vértice, o
    parâmetro e a abertura); ela não faz nenhuma conta de geometria e pode ser usada
    já no notebook 13. A variável ao quadrado é a perpendicular ao eixo; o coeficiente
    do outro lado é 2p, com sinal de menos quando a parábola abre para baixo ou para
    a esquerda.

    Parâmetros:
        parabola: a tupla (vertice, p, abertura), com p > 0.
        casas: número máximo de casas decimais (inteiros aparecem sem casas).

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se p não for positivo ou se a abertura não for válida.

    Exemplo:
        >>> texto_equacao_parabola(((0, 0), 4, "cima"))
        'x² = 8y'
        >>> texto_equacao_parabola(((2, 1), 4, "cima"))
        '(x − 2)² = 8(y − 1)'
    """
    vertice, p, abertura = _como_parabola(parabola)
    x0, y0 = vertice
    if abertura in ("cima", "baixo"):
        quadrado = _texto_quadrado_da_diferenca("x", x0, casas)
        primeiro_grau = _texto_diferenca("y", y0, casas)
    else:
        quadrado = _texto_quadrado_da_diferenca("y", y0, casas)
        primeiro_grau = _texto_diferenca("x", x0, casas)
    # O coeficiente 2p: "1" não é escrito (x² = y) e o sinal vem da abertura.
    numero = _formatar_valor_absoluto(2 * p, casas)
    if numero == "1":
        numero = ""
    sinal = _MENOS if abertura in ("baixo", "esquerda") else ""
    return f"{quadrado} = {sinal}{numero}{primeiro_grau}"


def texto_equacao_conica_geral(
    coeficientes: Conica, casas: int = 2, variaveis: tuple[str, str] = ("x", "y")
) -> str:
    """Escreve a equação Ax² + Bxy + Cy² + Dx + Ey + F = 0 em texto limpo.

    Como as outras funções de texto, ela só escreve o que recebe: não classifica, não
    simplifica e não confere se a equação representa mesmo uma curva. Pode ser usada
    já no notebook 14.

    Parâmetros:
        coeficientes: a tupla (A, B, C, D, E, F).
        casas: número máximo de casas decimais (inteiros aparecem sem casas).
        variaveis: os nomes das duas variáveis. Use ("x'", "y'") para escrever a
            equação num sistema de eixos novo.

    Retorna:
        O texto da equação, com vírgula decimal e o sinal de menos tipográfico (−).

    Levanta:
        ValueError: se os coeficientes não forem seis números.

    Exemplo:
        >>> texto_equacao_conica_geral((5, -6, 5, 0, 0, -8))
        '5x² − 6xy + 5y² − 8 = 0'
        >>> texto_equacao_conica_geral((2, 0, 8, 0, 0, -8), variaveis=("x'", "y'"))
        "2x'² + 8y'² − 8 = 0"
    """
    A, B, C, D, E, F = _como_conica(coeficientes, exigir_segundo_grau=False)
    vx, vy = variaveis
    termos = [(A, f"{vx}²"), (B, f"{vx}{vy}"), (C, f"{vy}²"), (D, vx), (E, vy), (F, "")]
    return f"{_juntar_termos(termos, casas)} = 0"


# ==================================================================================
# Desenho no espaço
# ==================================================================================
# (Esta seção começa no notebook 16, "Sistema de coordenadas no espaço".)


# ==================================================================================
# Ferramentas já estudadas
# ==================================================================================
# Regra das caixas abertas: cada função abaixo foi deduzida e programada por você num
# notebook, e só é usada pelo `uga` a partir do notebook seguinte.
# Todas funcionam no plano, (x, y), e no espaço, (x, y, z).
def distancia(a: Ponto, b: Ponto) -> float:
    """Calcula a distância entre os pontos A e B.

    Deduzida no notebook 01 (Plano cartesiano, ponto e distância).

    É o Teorema de Pitágoras aplicado às diferenças de coordenadas:
    d = √((x_B − x_A)² + (y_B − y_A)²). No espaço, entra também (z_B − z_A)².

    Parâmetros:
        a: o ponto A, como (x, y) ou (x, y, z).
        b: o ponto B, com a mesma quantidade de coordenadas.

    Retorna:
        A distância, um número maior ou igual a zero.

    Levanta:
        ValueError: se os pontos tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> distancia((1, 2), (4, 6))
        5.0
    """
    pa, pb = _como_coordenadas(a), _como_coordenadas(b)
    _conferir_mesma_dimensao(pa, pb)
    # Soma dos quadrados das diferenças, coordenada a coordenada, e depois a raiz.
    soma_dos_quadrados = sum((cb - ca) ** 2 for ca, cb in zip(pa, pb))
    return float(math.sqrt(soma_dos_quadrados))


def ponto_medio(a: Ponto, b: Ponto) -> tuple[float, ...]:
    """Calcula o ponto médio do segmento AB.

    Deduzido no notebook 01 (Plano cartesiano, ponto e distância).

    É a média dos dois pontos, coordenada a coordenada: ((x_A + x_B)/2, ...).

    Parâmetros:
        a: o ponto A, como (x, y) ou (x, y, z).
        b: o ponto B, com a mesma quantidade de coordenadas.

    Retorna:
        O ponto médio, como uma tupla.

    Levanta:
        ValueError: se os pontos tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> ponto_medio((-2, 5), (6, -1))
        (2.0, 2.0)
    """
    pa, pb = _como_coordenadas(a), _como_coordenadas(b)
    _conferir_mesma_dimensao(pa, pb)
    return tuple(float((ca + cb) / 2) for ca, cb in zip(pa, pb))


def ponto_do_segmento(a: Ponto, b: Ponto, t: float) -> tuple[float, ...]:
    """Calcula o ponto que está na fração t do caminho de A até B.

    Deduzido no notebook 01 (Plano cartesiano, ponto e distância).

    P = (x_A + t·Δx, y_A + t·Δy). Com t = 0, P = A; com t = 1, P = B; com t = 1/2,
    P é o ponto médio. Qualquer t real é aceito: com t < 0 ou t > 1, o ponto sai do
    segmento e anda sobre a reta AB (a equação paramétrica da reta, notebook 04).

    Parâmetros:
        a: o ponto A, como (x, y) ou (x, y, z).
        b: o ponto B, com a mesma quantidade de coordenadas.
        t: a fração do caminho (um número real qualquer).

    Retorna:
        O ponto P, como uma tupla.

    Levanta:
        ValueError: se os pontos tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> ponto_do_segmento((-1, 2), (8, -4), 1 / 3)
        (2.0, 0.0)
    """
    pa, pb = _como_coordenadas(a), _como_coordenadas(b)
    _conferir_mesma_dimensao(pa, pb)
    return tuple(float(ca + t * (cb - ca)) for ca, cb in zip(pa, pb))


def baricentro(a: Ponto, b: Ponto, c: Ponto) -> tuple[float, ...]:
    """Calcula o baricentro G do triângulo ABC.

    Deduzido no notebook 01 (Plano cartesiano, ponto e distância).

    É a média dos três vértices, coordenada a coordenada: ((x_A + x_B + x_C)/3, ...).

    Parâmetros:
        a: o vértice A, como (x, y) ou (x, y, z).
        b: o vértice B, com a mesma quantidade de coordenadas.
        c: o vértice C, com a mesma quantidade de coordenadas.

    Retorna:
        O baricentro, como uma tupla.

    Levanta:
        ValueError: se os pontos tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> baricentro((2, 1), (7, 3), (3, 8))
        (4.0, 4.0)
    """
    pa, pb, pc = _como_coordenadas(a), _como_coordenadas(b), _como_coordenadas(c)
    _conferir_mesma_dimensao(pa, pb)
    _conferir_mesma_dimensao(pa, pc)
    return tuple(float((ca + cb + cc) / 3) for ca, cb, cc in zip(pa, pb, pc))


def area_orientada(a: Ponto, b: Ponto, c: Ponto) -> float:
    """Calcula a área orientada (área com sinal) do triângulo ABC.

    Deduzida no notebook 02 (Alinhamento e áreas por determinantes).

    É D/2, em que D é o determinante dos três pontos:
    D = x_A(y_B − y_C) + x_B(y_C − y_A) + x_C(y_A − y_B).
    O resultado é positivo quando o percurso A → B → C é anti-horário, negativo
    quando é horário e zero quando os três pontos estão alinhados.

    Parâmetros:
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y).
        c: o ponto C, como (x, y).

    Retorna:
        A área orientada, um número que pode ser positivo, negativo ou zero.

    Exemplo:
        >>> area_orientada((0, 0), (4, 0), (1, 3))
        6.0
        >>> area_orientada((0, 0), (1, 3), (4, 0))
        -6.0
    """
    xa, ya = _como_ponto_2d(a)
    xb, yb = _como_ponto_2d(b)
    xc, yc = _como_ponto_2d(c)
    determinante = xa * (yb - yc) + xb * (yc - ya) + xc * (ya - yb)
    return float(determinante / 2)


def area_triangulo(a: Ponto, b: Ponto, c: Ponto) -> float:
    """Calcula a área do triângulo ABC a partir das coordenadas dos vértices.

    Deduzida no notebook 02 (Alinhamento e áreas por determinantes).

    É o valor absoluto da área orientada: S = |D| / 2.

    Parâmetros:
        a: o vértice A, como (x, y).
        b: o vértice B, como (x, y).
        c: o vértice C, como (x, y).

    Retorna:
        A área, um número maior ou igual a zero (zero se os pontos estão alinhados).

    Exemplo:
        >>> area_triangulo((1, 2), (5, 3), (2, 7))
        9.5
    """
    return abs(area_orientada(a, b, c))


def orientacao(
    a: Ponto, b: Ponto, c: Ponto, tolerancia: float = TOLERANCIA
) -> str:
    """Diz em que sentido é o percurso A → B → C.

    Deduzida no notebook 02 (Alinhamento e áreas por determinantes).

    Usa o sinal do determinante dos três pontos, D: positivo é anti-horário,
    negativo é horário e zero (a menos da tolerância) quer dizer pontos alinhados.
    Os textos devolvidos não têm acento, porque são valores usados no código.

    Parâmetros:
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y).
        c: o ponto C, como (x, y).
        tolerancia: se |D| for menor ou igual a este número, D conta como zero.

    Retorna:
        Exatamente um destes textos: "anti-horario", "horario" ou "alinhados".

    Exemplo:
        >>> orientacao((0, 0), (4, 0), (1, 3))
        'anti-horario'
    """
    determinante = 2 * area_orientada(a, b, c)
    if abs(determinante) <= tolerancia:
        return "alinhados"
    return "anti-horario" if determinante > 0 else "horario"


def estao_alinhados(
    a: Ponto, b: Ponto, c: Ponto, tolerancia: float = TOLERANCIA
) -> bool:
    """Diz se os pontos A, B e C estão sobre uma mesma reta.

    Deduzida no notebook 02 (Alinhamento e áreas por determinantes).

    Condição de alinhamento: o determinante dos três pontos vale zero.

    Parâmetros:
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y).
        c: o ponto C, como (x, y).
        tolerancia: se |D| for menor ou igual a este número, D conta como zero.

    Retorna:
        True se os pontos estão alinhados; False se formam um triângulo.

    Exemplo:
        >>> estao_alinhados((0, 5), (2, 5), (7, 5))
        True
    """
    return orientacao(a, b, c, tolerancia) == "alinhados"


def area_poligono(vertices: Sequence[Ponto]) -> float:
    """Calcula a área de um polígono pela fórmula do cadarço.

    Deduzida no notebook 02 (Alinhamento e áreas por determinantes).

    S = ½·|Σ (x_i·y_(i+1) − x_(i+1)·y_i)|, com o vértice depois do último voltando
    a ser o primeiro. Cada parcela é o dobro da área orientada do triângulo formado
    pela origem e por um lado do polígono.

    Os vértices devem estar em ordem (seguindo o contorno), sem que os lados se
    cruzem. O sentido (horário ou anti-horário) não importa.

    Parâmetros:
        vertices: os vértices, cada um como (x, y), na ordem do contorno.

    Retorna:
        A área do polígono.

    Levanta:
        ValueError: se houver menos de 3 vértices.

    Exemplo:
        >>> area_poligono([(0, 0), (6, 0), (5, 4), (1, 5)])
        22.5
    """
    if len(vertices) < 3:
        raise ValueError("Um polígono precisa de pelo menos 3 vértices.")
    pontos = [_como_ponto_2d(v) for v in vertices]
    n = len(pontos)
    soma = 0.0
    for i in range(n):
        xi, yi = pontos[i]
        xj, yj = pontos[(i + 1) % n]   # o "% n" faz o último vértice voltar ao primeiro
        soma += xi * yj - xj * yi
    return float(abs(soma) / 2)


# --- Vetores (notebook 03) ---
# As ferramentas abaixo aceitam tuplas, listas ou arrays do NumPy e devolvem arrays
# (ou números). Quase todas valem no plano e no espaço; perpendicular e
# determinante_vetores são só do plano.
def vetor(a: Ponto, b: Ponto) -> np.ndarray:
    """Calcula o vetor AB, que leva o ponto A ao ponto B.

    Deduzida no notebook 03 (Vetores no plano).

    AB = B − A, coordenada a coordenada: é o deslocamento (Δx, Δy) do notebook 01.

    Parâmetros:
        a: o ponto A, como (x, y) ou (x, y, z).
        b: o ponto B, com a mesma quantidade de coordenadas.

    Retorna:
        O vetor AB, como array do NumPy.

    Levanta:
        ValueError: se os pontos tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> vetor((2, -1), (5, 3))
        array([3., 4.])
    """
    pa, pb = _como_coordenadas(a), _como_coordenadas(b)
    _conferir_mesma_dimensao(pa, pb)
    return pb - pa


def modulo(v: Ponto) -> float:
    """Calcula o módulo (o comprimento) do vetor v.

    Deduzida no notebook 03 (Vetores no plano).

    |v| = √(vx² + vy²) (no espaço, entra também vz²): é a fórmula da distância do
    notebook 01, entre a origem e a ponta do vetor.

    Parâmetros:
        v: o vetor, como (x, y) ou (x, y, z).

    Retorna:
        O módulo, um número maior ou igual a zero.

    Exemplo:
        >>> modulo((3, 4))
        5.0
    """
    coordenadas = _como_vetor(v)
    return float(math.sqrt(sum(c**2 for c in coordenadas)))


def versor(v: Ponto) -> np.ndarray:
    """Calcula o versor de v: o vetor de comprimento 1 com a direção e o sentido de v.

    Deduzida no notebook 03 (Vetores no plano).

    versor = v / |v|.

    Parâmetros:
        v: o vetor, como (x, y) ou (x, y, z).

    Retorna:
        O versor, como array do NumPy.

    Levanta:
        ValueError: se v for o vetor nulo, que não tem direção.

    Exemplo:
        >>> versor((3, 4))
        array([0.6, 0.8])
    """
    coordenadas = _como_vetor(v)
    comprimento = modulo(coordenadas)
    if comprimento < TOLERANCIA:
        raise ValueError("O vetor nulo não tem versor: ele não tem direção.")
    return coordenadas / comprimento


def produto_escalar(u: Ponto, v: Ponto) -> float:
    """Calcula o produto escalar u · v.

    Deduzida no notebook 03 (Vetores no plano).

    u · v = ux·vx + uy·vy (no espaço, + uz·vz). Também vale |u|·|v|·cos θ, em que θ é
    o ângulo entre os vetores: as duas fórmulas coincidem pela Lei dos Cossenos.

    Parâmetros:
        u: o primeiro vetor, como (x, y) ou (x, y, z).
        v: o segundo vetor, com a mesma quantidade de coordenadas.

    Retorna:
        O produto escalar (um número: positivo, negativo ou zero).

    Levanta:
        ValueError: se os vetores tiverem quantidades diferentes de coordenadas.

    Exemplo:
        >>> produto_escalar((1, 2, 3), (4, 5, 6))
        32.0
    """
    cu, cv = _como_vetor(u), _como_vetor(v)
    _conferir_mesma_dimensao(cu, cv)
    return float(sum(a * b for a, b in zip(cu, cv)))


def angulo_entre(u: Ponto, v: Ponto) -> float:
    """Calcula o ângulo entre os vetores u e v, em GRAUS, de 0° a 180°.

    Deduzida no notebook 03 (Vetores no plano).

    cos θ = (u · v) / (|u|·|v|). Antes do arco-cosseno, o cosseno é limitado ao
    intervalo [−1, 1]: um erro de arredondamento (como 1.0000000002) faria o
    math.acos dar erro.

    Parâmetros:
        u: o primeiro vetor, como (x, y) ou (x, y, z).
        v: o segundo vetor, com a mesma quantidade de coordenadas.

    Retorna:
        O ângulo, em graus.

    Levanta:
        ValueError: se um dos vetores for nulo (o vetor nulo não tem direção, então
            não forma ângulo com nenhum vetor).

    Exemplo:
        >>> round(angulo_entre((3, 1), (1, 2)), 6)
        45.0
    """
    modulo_u, modulo_v = modulo(u), modulo(v)
    if modulo_u < TOLERANCIA or modulo_v < TOLERANCIA:
        raise ValueError(
            "O vetor nulo não tem direção: não existe ângulo entre ele e outro vetor."
        )
    cosseno = produto_escalar(u, v) / (modulo_u * modulo_v)
    cosseno = max(-1.0, min(1.0, cosseno))
    # math.acos devolve radianos; convertemos para graus.
    return math.degrees(math.acos(cosseno))


def projecao(u: Ponto, v: Ponto) -> np.ndarray:
    """Calcula a projeção ortogonal (vetorial) de u sobre v: a "sombra" de u na
    direção de v.

    Deduzida no notebook 03 (Vetores no plano).

    proj = ((u · v) / |v|²) · v. Se u · v < 0, a projeção aponta para o lado
    contrário de v.

    Parâmetros:
        u: o vetor que é projetado, como (x, y) ou (x, y, z).
        v: o vetor que dá a direção, com a mesma quantidade de coordenadas.

    Retorna:
        A projeção, como array do NumPy.

    Levanta:
        ValueError: se v for o vetor nulo (ele não define uma direção).

    Exemplo:
        >>> projecao((4, 3), (2, 1))
        array([4.4, 2.2])
    """
    cv = _como_vetor(v)
    quadrado_do_modulo = produto_escalar(cv, cv)
    if quadrado_do_modulo < TOLERANCIA:
        raise ValueError(
            "Não dá para projetar sobre o vetor nulo: ele não define uma direção."
        )
    return (produto_escalar(u, cv) / quadrado_do_modulo) * cv


def perpendicular(v: Ponto) -> np.ndarray:
    """Gira o vetor v = (a, b) de 90° no sentido anti-horário: devolve (−b, a).

    Deduzida no notebook 03 (Vetores no plano).

    O resultado é sempre perpendicular a v, porque a·(−b) + b·a = 0, e tem o mesmo
    módulo. Só vale no plano.

    Parâmetros:
        v: o vetor, como (x, y).

    Retorna:
        O vetor girado, como array do NumPy.

    Exemplo:
        >>> perpendicular((3, 1))
        array([-1.,  3.])
    """
    a, b = _como_ponto_2d(v)
    return np.array([-b, a])


def determinante_vetores(u: Ponto, v: Ponto) -> float:
    """Calcula o determinante de dois vetores do plano: ux·vy − uy·vx.

    Deduzida no notebook 03 (Vetores no plano).

    O valor absoluto é a área do paralelogramo de lados u e v (|u|·|v|·sen θ). O
    sinal é positivo quando o giro de u para v (pelo caminho menor) é anti-horário,
    negativo quando é horário e zero quando os vetores são paralelos. Só vale no
    plano: no espaço, o notebook 18 traz o produto vetorial.

    Parâmetros:
        u: o primeiro vetor, como (x, y).
        v: o segundo vetor, como (x, y).

    Retorna:
        O determinante (um número: positivo, negativo ou zero).

    Exemplo:
        >>> determinante_vetores((3, 1), (1, 2))
        5.0
    """
    ux, uy = _como_ponto_2d(u)
    vx, vy = _como_ponto_2d(v)
    return float(ux * vy - uy * vx)


# --- Retas (notebook 04) ---
# Todas recebem e devolvem retas no formato (a, b, c) da equação geral
# ax + by + c = 0. Duas tuplas proporcionais, como (3, -4, 10) e (6, -8, 20), são a
# mesma reta: para comparar retas, use mesma_reta, nunca ==.
def reta_por_dois_pontos(p1: Ponto, p2: Ponto) -> tuple[float, float, float]:
    """Encontra a equação geral da reta que passa por dois pontos.

    Deduzida no notebook 04 (Equações da reta).

    Vem da condição de alinhamento do notebook 02 com um ponto genérico P(x, y):
    a = y1 − y2, b = x2 − x1 e c = x1·y2 − x2·y1.

    Parâmetros:
        p1: um ponto da reta, como (x, y).
        p2: outro ponto da reta, diferente de p1.

    Retorna:
        A tupla (a, b, c).

    Levanta:
        ValueError: se os dois pontos forem iguais.

    Exemplo:
        >>> reta_por_dois_pontos((-6, -2), (-2, 1))
        (-3.0, 4.0, -10.0)
    """
    x1, y1 = _como_ponto_2d(p1)
    x2, y2 = _como_ponto_2d(p2)
    if abs(x2 - x1) < TOLERANCIA and abs(y2 - y1) < TOLERANCIA:
        raise ValueError(
            "Os dois pontos são iguais: é preciso dois pontos distintos para "
            "determinar uma reta."
        )
    return float(y1 - y2), float(x2 - x1), float(x1 * y2 - x2 * y1)


def reta_por_ponto_e_normal(p: Ponto, n: Ponto) -> tuple[float, float, float]:
    """Encontra a equação geral da reta que passa por P e é perpendicular a n.

    Deduzida no notebook 04 (Equações da reta).

    nx·(x − x0) + ny·(y − y0) = 0, ou seja, a = nx, b = ny e c = −(nx·x0 + ny·y0).

    Parâmetros:
        p: um ponto da reta, como (x0, y0).
        n: um vetor normal (perpendicular) à reta, como (nx, ny).

    Retorna:
        A tupla (a, b, c).

    Levanta:
        ValueError: se n for o vetor nulo (ele não define uma direção).

    Exemplo:
        >>> reta_por_ponto_e_normal((2, -1), (3, 4))
        (3.0, 4.0, -2.0)
    """
    x0, y0 = _como_ponto_2d(p)
    nx, ny = _como_ponto_2d(n)
    if abs(nx) < TOLERANCIA and abs(ny) < TOLERANCIA:
        raise ValueError(
            "O vetor normal não pode ser o vetor nulo: ele não define uma direção."
        )
    return float(nx), float(ny), float(-(nx * x0 + ny * y0))


def reta_por_ponto_e_diretor(p: Ponto, v: Ponto) -> tuple[float, float, float]:
    """Encontra a equação geral da reta que passa por P e é paralela a v.

    Deduzida no notebook 04 (Equações da reta).

    Gira o vetor diretor v = (vx, vy) de 90° para obter um vetor normal (−vy, vx) e
    usa `reta_por_ponto_e_normal`.

    Parâmetros:
        p: um ponto da reta, como (x0, y0).
        v: um vetor diretor (paralelo) da reta, como (vx, vy).

    Retorna:
        A tupla (a, b, c).

    Levanta:
        ValueError: se v for o vetor nulo (ele não define uma direção).

    Exemplo:
        >>> reta_por_ponto_e_diretor((1, -3), (2, 5))
        (-5.0, 2.0, 11.0)
    """
    vx, vy = _como_ponto_2d(v)
    if abs(vx) < TOLERANCIA and abs(vy) < TOLERANCIA:
        raise ValueError(
            "O vetor diretor não pode ser o vetor nulo: ele não define uma direção."
        )
    return reta_por_ponto_e_normal(p, (-vy, vx))


def reta_por_ponto_e_inclinacao(p: Ponto, m: float) -> tuple[float, float, float]:
    """Encontra a equação geral da reta que passa por P com coeficiente angular m.

    Deduzida no notebook 04 (Equações da reta).

    Da equação fundamental y − y0 = m(x − x0): mx − y + (y0 − m·x0) = 0.

    Parâmetros:
        p: um ponto da reta, como (x0, y0).
        m: o coeficiente angular (a reta não pode ser vertical).

    Retorna:
        A tupla (a, b, c) = (m, −1, y0 − m·x0).

    Exemplo:
        >>> reta_por_ponto_e_inclinacao((2, 3), -2)
        (-2.0, -1.0, 7.0)
    """
    x0, y0 = _como_ponto_2d(p)
    return float(m), -1.0, float(y0 - m * x0)


def pertence_a_reta(p: Ponto, reta: Reta, tolerancia: float = TOLERANCIA) -> bool:
    """Diz se o ponto P está na reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    Substitui as coordenadas de P na equação e confere se dá zero. Para o teste não
    depender da "escala" da equação (3x − 4y + 10 = 0 e 300x − 400y + 1000 = 0 são a
    mesma reta), o valor é dividido por √(a² + b²) antes de ser comparado com a
    tolerância.

    Parâmetros:
        p: o ponto, como (x, y).
        reta: a tupla (a, b, c).
        tolerancia: quão perto de zero o valor precisa estar.

    Retorna:
        True se P está na reta; False caso contrário.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> pertence_a_reta((6, 7), (-3, 4, -10))
        True
    """
    a, b, c = _como_reta(reta)
    x, y = _como_ponto_2d(p)
    return bool(abs(a * x + b * y + c) / math.hypot(a, b) <= tolerancia)


def coeficiente_angular(reta: Reta) -> float | None:
    """Calcula o coeficiente angular m = −a/b da reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        O coeficiente angular, ou None se a reta for vertical (b = 0), porque reta
        vertical não tem coeficiente angular.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> coeficiente_angular((-3, 4, -10))
        0.75
    """
    a, b, _ = _como_reta(reta)
    if abs(b) < TOLERANCIA:
        return None
    return -a / b + 0.0   # o "+ 0.0" transforma um −0.0 em 0.0


def forma_reduzida(reta: Reta) -> tuple[float, float] | None:
    """Calcula (m, q) da equação reduzida y = mx + q da reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    Isolando y: m = −a/b e q = −c/b.

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        A tupla (m, q), ou None se a reta for vertical (b = 0).

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> forma_reduzida((-3, 4, -10))
        (0.75, 2.5)
    """
    a, b, c = _como_reta(reta)
    if abs(b) < TOLERANCIA:
        return None
    return -a / b + 0.0, -c / b + 0.0


def inclinacao(reta: Reta) -> float:
    """Calcula a inclinação θ da reta, em GRAUS, com 0° ≤ θ < 180°.

    Deduzida no notebook 04 (Equações da reta).

    θ = arctg m, somando 180° quando o resultado é negativo. Reta vertical: 90°.

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        A inclinação, em graus.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> round(inclinacao((1, 1, 0)), 6)
        135.0
    """
    m = coeficiente_angular(reta)
    if m is None:
        return 90.0
    theta = math.degrees(math.atan(m))   # atan devolve radianos; convertemos
    return theta + 180 if theta < 0 else theta + 0.0


def vetor_normal(reta: Reta) -> np.ndarray:
    """Devolve o vetor normal (a, b) da reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        O vetor (a, b), perpendicular à reta, como array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> vetor_normal((3, -4, 10))
        array([ 3., -4.])
    """
    a, b, _ = _como_reta(reta)
    return np.array([a, b])


def vetor_diretor(reta: Reta) -> np.ndarray:
    """Devolve um vetor diretor (b, −a) da reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    É o vetor normal (a, b) girado 90° no sentido horário: paralelo à reta.

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        O vetor (b, −a), como array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> vetor_diretor((3, -4, 10))
        array([-4., -3.])
    """
    a, b, _ = _como_reta(reta)
    return np.array([b, -a]) + 0.0


def intersecoes_com_eixos(reta: Reta) -> dict[str, float | None]:
    """Encontra onde a reta ax + by + c = 0 corta os eixos.

    Deduzida no notebook 04 (Equações da reta).

    Fazendo y = 0, a reta corta o eixo x em p = −c/a; fazendo x = 0, ela corta o
    eixo y em q = −c/b.

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        O dicionário {"x": p, "y": q}. Se a reta for paralela a um eixo (ou for o
        próprio eixo), o valor correspondente é None. Uma reta pela origem tem os
        dois valores iguais a 0.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> intersecoes_com_eixos((3, 2, -6))
        {'x': 2.0, 'y': 3.0}
    """
    a, b, c = _como_reta(reta)
    p = None if abs(a) < TOLERANCIA else -c / a + 0.0
    q = None if abs(b) < TOLERANCIA else -c / b + 0.0
    return {"x": p, "y": q}


def mesma_reta(r: Reta, s: Reta, tolerancia: float = TOLERANCIA) -> bool:
    """Diz se as tuplas r e s representam a mesma reta (se são proporcionais).

    Deduzida no notebook 04 (Equações da reta).

    As duas tuplas são primeiro divididas pelo próprio tamanho, √(a² + b² + c²),
    para a comparação não depender da escala. Depois, os três "produtos cruzados"
    (a1·b2 − a2·b1, a1·c2 − a2·c1 e b1·c2 − b2·c1) precisam ser zero.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).
        tolerancia: quão perto de zero os produtos cruzados precisam estar.

    Retorna:
        True se r e s são a mesma reta; False caso contrário.

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> mesma_reta((3, 2, -5), (6, 4, -10))
        True
    """
    u = np.array(_como_reta(r))
    v = np.array(_como_reta(s))
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
    cruzados = [u[0] * v[1] - v[0] * u[1], u[0] * v[2] - v[0] * u[2],
                u[1] * v[2] - v[1] * u[2]]
    return all(abs(valor) <= tolerancia for valor in cruzados)


def ponto_da_reta(reta: Reta) -> np.ndarray:
    """Devolve um ponto da reta ax + by + c = 0.

    Deduzida no notebook 04 (Equações da reta).

    O ponto escolhido é o mais perto da origem: −c/(a² + b²)·(a, b). Ele está na
    reta porque a·(−c·a) + b·(−c·b) = −c·(a² + b²), e somando c dá zero. Ele é o
    mais perto da origem porque é o pé da perpendicular baixada da origem até a reta
    (veja `pe_da_perpendicular`, do notebook 06, com P = (0, 0)).

    Parâmetros:
        reta: a tupla (a, b, c).

    Retorna:
        Um ponto da reta, como array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> ponto_da_reta((1, 0, -2))
        array([2., 0.])
    """
    a, b, c = _como_reta(reta)
    return -c / (a**2 + b**2) * np.array([a, b]) + 0.0


def mediatriz(a: Ponto, b: Ponto) -> tuple[float, float, float]:
    """Encontra a equação geral da mediatriz do segmento AB.

    Deduzida no notebook 04 (Equações da reta).

    A mediatriz é o lugar geométrico dos pontos equidistantes de A e de B. Ela passa
    pelo ponto médio M de AB e tem o vetor AB como vetor normal:
    (x_B − x_A)·(x − x_M) + (y_B − y_A)·(y − y_M) = 0.

    Parâmetros:
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y), diferente de A.

    Retorna:
        A tupla (a, b, c) da mediatriz.

    Levanta:
        ValueError: se A e B forem o mesmo ponto (não há segmento).

    Exemplo:
        >>> mediatriz((1, 2), (5, 4))
        (4.0, 2.0, -18.0)
    """
    pa, pb = _como_ponto_2d(a), _como_ponto_2d(b)
    if _eh_nulo(pb - pa):
        raise ValueError(
            "A e B são o mesmo ponto: não há segmento, então não há mediatriz."
        )
    return reta_por_ponto_e_normal(ponto_medio(pa, pb), vetor(pa, pb))


# --- Posições relativas de retas (notebook 05) ---
# Tudo se decide pelos vetores normais (a, b): o determinante deles diz se as retas
# têm a mesma direção, e o produto escalar diz se elas são perpendiculares.
def posicao_relativa(r: Reta, s: Reta, tolerancia: float = TOLERANCIA) -> str:
    """Diz se as retas r e s são coincidentes, paralelas ou concorrentes.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    Calcula Δ = a1·b2 − a2·b1, o determinante dos dois vetores normais. Se Δ ≠ 0,
    as retas são concorrentes. Se Δ = 0, elas têm a mesma direção: são coincidentes
    quando as tuplas são proporcionais (`mesma_reta`) e paralelas distintas quando
    não são. Para o teste não depender da escala das equações, Δ é dividido pelo
    produto dos módulos dos normais (assim ele vira o seno do ângulo entre eles).

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).
        tolerancia: quão perto de zero Δ (já dividido) precisa estar.

    Retorna:
        Exatamente um destes textos: "coincidentes", "paralelas" ou "concorrentes".

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> posicao_relativa((2, -3, 1), (4, -6, 5))
        'paralelas'
    """
    n1, n2 = vetor_normal(r), vetor_normal(s)
    delta = determinante_vetores(n1, n2) / (modulo(n1) * modulo(n2))
    if abs(delta) > tolerancia:
        return "concorrentes"
    return "coincidentes" if mesma_reta(r, s, tolerancia) else "paralelas"


def sao_perpendiculares(r: Reta, s: Reta, tolerancia: float = TOLERANCIA) -> bool:
    """Diz se as retas r e s são perpendiculares.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    Condição: o produto escalar dos normais é zero, a1·a2 + b1·b2 = 0. Vale para
    todas as retas, inclusive as verticais. Para o teste não depender da escala das
    equações, o produto escalar é dividido pelo produto dos módulos dos normais
    (vira o cosseno do ângulo entre eles) antes de ser comparado com a tolerância.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).
        tolerancia: quão perto de zero o cosseno precisa estar.

    Retorna:
        True se r e s são perpendiculares; False caso contrário.

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> sao_perpendiculares((1, 0, -3), (0, 1, 1))
        True
    """
    n1, n2 = vetor_normal(r), vetor_normal(s)
    cosseno = produto_escalar(n1, n2) / (modulo(n1) * modulo(n2))
    return abs(cosseno) <= tolerancia


def intersecao_retas(r: Reta, s: Reta) -> np.ndarray | None:
    """Encontra o ponto onde as retas r e s se cruzam.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    É a solução do sistema a1·x + b1·y = −c1 e a2·x + b2·y = −c2 pela Regra de
    Cramer (módulo 03): com Δ = a1·b2 − a2·b1,
    x = (b1·c2 − b2·c1) / Δ e y = (c1·a2 − c2·a1) / Δ.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).

    Retorna:
        O ponto de interseção, como array do NumPy, ou None se as retas forem
        paralelas ou coincidentes (Δ = 0: não há um único ponto comum).

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> intersecao_retas((1, 1, -5), (2, -1, -1))
        array([2., 3.])
    """
    if posicao_relativa(r, s) != "concorrentes":
        return None
    a1, b1, c1 = _como_reta(r)
    a2, b2, c2 = _como_reta(s)
    delta = a1 * b2 - a2 * b1
    x = (b1 * c2 - b2 * c1) / delta
    y = (c1 * a2 - c2 * a1) / delta
    return np.array([x, y]) + 0.0   # o "+ 0.0" transforma um −0.0 em 0.0


def angulo_entre_retas(r: Reta, s: Reta) -> float:
    """Calcula o ângulo entre as retas r e s, em GRAUS, de 0° a 90°.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    O ângulo entre duas retas é o MENOR dos ângulos que elas formam. Pelos normais:
    cos θ = |n1 · n2| / (|n1|·|n2|). O valor absoluto garante o ângulo agudo (ou
    reto). Antes do arco-cosseno, o cosseno é limitado a [−1, 1], por causa dos
    erros de arredondamento. Retas paralelas ou coincidentes formam ângulo de 0°.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).

    Retorna:
        O ângulo, em graus.

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> round(angulo_entre_retas((1, -2, 4), (3, -1, -2)), 6)
        45.0
    """
    if posicao_relativa(r, s) != "concorrentes":
        # Mesma direção: o ângulo é 0°. Devolvemos 0 direto porque, perto de
        # cos θ = 1, o arco-cosseno amplia os erros de arredondamento.
        return 0.0
    n1, n2 = vetor_normal(r), vetor_normal(s)
    cosseno = abs(produto_escalar(n1, n2)) / (modulo(n1) * modulo(n2))
    cosseno = max(-1.0, min(1.0, cosseno))
    # math.acos devolve radianos; convertemos para graus.
    return math.degrees(math.acos(cosseno))


def reta_paralela_por_ponto(r: Reta, p: Ponto) -> tuple[float, float, float]:
    """Encontra a reta paralela a r que passa pelo ponto P.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    A paralela tem o MESMO vetor normal (a, b) de r: a(x − x0) + b(y − y0) = 0. Se P
    estiver em r, a resposta é a própria r.

    Parâmetros:
        r: a reta, (a, b, c).
        p: o ponto P, como (x0, y0).

    Retorna:
        A tupla (a, b, c) da paralela.

    Levanta:
        ValueError: se a tupla de r tiver a = 0 e b = 0.

    Exemplo:
        >>> reta_paralela_por_ponto((3, -1, 7), (1, -2))
        (3.0, -1.0, -5.0)
    """
    return reta_por_ponto_e_normal(p, vetor_normal(r))


def reta_perpendicular_por_ponto(r: Reta, p: Ponto) -> tuple[float, float, float]:
    """Encontra a reta perpendicular a r que passa pelo ponto P.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    O vetor normal da perpendicular é um vetor DIRETOR de r. Aqui usamos (−b, a), o
    normal de r girado 90° (`perpendicular`): −b(x − x0) + a(y − y0) = 0.

    Parâmetros:
        r: a reta, (a, b, c).
        p: o ponto P, como (x0, y0).

    Retorna:
        A tupla (a, b, c) da perpendicular.

    Levanta:
        ValueError: se a tupla de r tiver a = 0 e b = 0.

    Exemplo:
        >>> reta_perpendicular_por_ponto((3, -1, 7), (1, -2))
        (1.0, 3.0, 5.0)
    """
    return reta_por_ponto_e_normal(p, perpendicular(vetor_normal(r)))


def tres_retas_concorrentes(
    r: Reta, s: Reta, t: Reta, tolerancia: float = TOLERANCIA
) -> bool:
    """Diz se as retas r, s e t passam por um mesmo ponto.

    Deduzida no notebook 05 (Posições relativas e ângulo entre retas).

    Duas condições juntas: o determinante 3 × 3 dos coeficientes (cada reta numa
    linha) vale zero E pelo menos duas das retas são concorrentes. A segunda condição
    é necessária porque o determinante também vale zero quando as três retas são
    paralelas, e aí não há ponto comum. Para o teste não depender da escala das
    equações, cada linha do determinante é dividida pelo próprio tamanho.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).
        t: a terceira reta, (a3, b3, c3).
        tolerancia: quão perto de zero o determinante precisa estar.

    Retorna:
        True se as três retas passam por um mesmo ponto; False caso contrário.

    Levanta:
        ValueError: se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> tres_retas_concorrentes((1, 1, -3), (2, -1, 0), (4, 1, -6))
        True
    """
    linhas = [np.array(_como_reta(reta)) for reta in (r, s, t)]
    matriz = np.array([linha / np.linalg.norm(linha) for linha in linhas])
    if abs(np.linalg.det(matriz)) > tolerancia:
        return False
    pares = [(r, s), (r, t), (s, t)]
    return any(posicao_relativa(p1, p2, tolerancia) == "concorrentes" for p1, p2 in pares)


# --- Distância de ponto a reta (notebook 06) ---
# Tudo sai de um único número: o valor de ax + by + c no ponto P. Dividido por
# √(a² + b²), ele é a distância com sinal; dividido por a² + b² e multiplicado pelo
# normal (a, b), ele é o caminho de P até a reta.
def valor_na_reta(p: Ponto, reta: Reta) -> float:
    """Substitui o ponto P na equação geral: devolve a·x_P + b·y_P + c.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    O valor é zero quando P está na reta. O sinal diz de que lado da reta P está:
    positivo do lado para onde o vetor normal (a, b) aponta, negativo do outro lado.

    Parâmetros:
        p: o ponto P, como (x, y).
        reta: a tupla (a, b, c).

    Retorna:
        O número a·x_P + b·y_P + c.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> valor_na_reta((7, 9), (3, 4, -12))
        45.0
    """
    a, b, c = _como_reta(reta)
    x, y = _como_ponto_2d(p)
    return float(a * x + b * y + c)


def distancia_orientada(p: Ponto, reta: Reta) -> float:
    """Calcula a distância COM SINAL do ponto P à reta ax + by + c = 0.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    É (a·x_P + b·y_P + c) / √(a² + b²): o comprimento da projeção de QP (com Q
    qualquer ponto da reta) sobre o vetor normal. Positiva do lado para onde (a, b)
    aponta, negativa do outro lado e zero na reta.

    Parâmetros:
        p: o ponto P, como (x, y).
        reta: a tupla (a, b, c).

    Retorna:
        A distância orientada.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> distancia_orientada((7, 9), (4, -3, -9))
        -1.6
    """
    a, b, _ = _como_reta(reta)
    return valor_na_reta(p, reta) / math.hypot(a, b)


def distancia_ponto_reta(p: Ponto, reta: Reta) -> float:
    """Calcula a distância do ponto P à reta ax + by + c = 0.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    d(P, r) = |a·x_P + b·y_P + c| / √(a² + b²). Não depende da escala da equação:
    multiplicar a equação por um número multiplica o numerador e o denominador pelo
    mesmo fator (em módulo).

    Parâmetros:
        p: o ponto P, como (x, y).
        reta: a tupla (a, b, c).

    Retorna:
        A distância, um número maior ou igual a zero.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> distancia_ponto_reta((7, 9), (3, 4, -12))
        9.0
    """
    return abs(distancia_orientada(p, reta))


def pe_da_perpendicular(p: Ponto, reta: Reta) -> np.ndarray:
    """Encontra o pé da perpendicular baixada de P sobre a reta: o ponto da reta mais
    próximo de P.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    H = P − (a·x_P + b·y_P + c) / (a² + b²) · (a, b): andar de P, contra o normal, a
    quantidade certa para cair na reta. Se P já estiver na reta, H = P.

    Parâmetros:
        p: o ponto P, como (x, y).
        reta: a tupla (a, b, c).

    Retorna:
        O pé H, como array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> pe_da_perpendicular((7, 9), (3, 4, -12))
        array([1.6, 1.8])
    """
    a, b, _ = _como_reta(reta)
    passo = valor_na_reta(p, reta) / (a**2 + b**2)
    return _como_ponto_2d(p) - passo * np.array([a, b]) + 0.0


def simetrico_em_relacao_a_reta(p: Ponto, reta: Reta) -> np.ndarray:
    """Encontra o simétrico P' do ponto P em relação à reta (o reflexo de P num
    espelho colocado sobre a reta).

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    A reta é a mediatriz de PP': o pé H é o ponto médio de PP', então P' = 2H − P,
    ou seja, P' = P − 2 · (a·x_P + b·y_P + c) / (a² + b²) · (a, b).

    Parâmetros:
        p: o ponto P, como (x, y).
        reta: a tupla (a, b, c).

    Retorna:
        O simétrico P', como array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> simetrico_em_relacao_a_reta((4, 2), (1, -1, 0))
        array([2., 4.])
    """
    return 2 * pe_da_perpendicular(p, reta) - _como_ponto_2d(p) + 0.0


def distancia_entre_paralelas(r: Reta, s: Reta) -> float:
    """Calcula a distância entre duas retas paralelas (ou coincidentes: zero).

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    Pega um ponto de r e calcula a distância dele até s. Assim a conta não depende
    da escala das equações (o atalho |c1 − c2| / √(a² + b²) exige equações com os
    mesmos a e b).

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).

    Retorna:
        A distância entre as retas, um número maior ou igual a zero.

    Levanta:
        ValueError: se as retas forem concorrentes, ou se alguma das tuplas tiver
            a = 0 e b = 0.

    Exemplo:
        >>> distancia_entre_paralelas((6, -8, 5), (3, -4, -10))
        2.5
    """
    posicao = posicao_relativa(r, s)
    if posicao == "concorrentes":
        raise ValueError(
            "As retas são concorrentes: a distância entre elas é zero no ponto de "
            "cruzamento, e não há uma 'distância entre retas'."
        )
    if posicao == "coincidentes":
        return 0.0
    return distancia_ponto_reta(ponto_da_reta(r), s)


def bissetrizes(r: Reta, s: Reta) -> tuple[tuple[float, float, float], ...]:
    """Encontra as duas bissetrizes dos ângulos formados por duas retas concorrentes.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    A bissetriz é o lugar geométrico dos pontos à mesma distância das duas retas:
    (a1·x + b1·y + c1) / √(a1² + b1²) = ± (a2·x + b2·y + c2) / √(a2² + b2²).
    Cada equação é dividida pelo módulo do seu normal; a soma e a diferença dão as
    duas bissetrizes, que são perpendiculares entre si.

    Parâmetros:
        r: a primeira reta, (a1, b1, c1).
        s: a segunda reta, (a2, b2, c2).

    Retorna:
        Uma tupla com as duas bissetrizes, cada uma como (a, b, c): primeiro a do
        sinal "+" (r − s = 0 depois de dividir), depois a do sinal "−" (r + s = 0).

    Levanta:
        ValueError: se as retas forem paralelas ou coincidentes (não formam ângulo),
            ou se alguma das tuplas tiver a = 0 e b = 0.

    Exemplo:
        >>> b1, b2 = bissetrizes((3, 4, -12), (4, -3, -9))
        >>> mesma_reta(b1, (-1, 7, -3)), mesma_reta(b2, (7, 1, -21))
        (True, True)
    """
    if posicao_relativa(r, s) != "concorrentes":
        raise ValueError(
            "As retas não são concorrentes (são paralelas ou coincidentes): elas não "
            "formam ângulo, então não há bissetrizes."
        )
    a1, b1, c1 = _como_reta(r)
    a2, b2, c2 = _como_reta(s)
    u = np.array([a1, b1, c1]) / math.hypot(a1, b1)   # r dividida pelo módulo do normal
    v = np.array([a2, b2, c2]) / math.hypot(a2, b2)   # s dividida pelo módulo do normal
    com_mais = u - v      # r/|n1| = + s/|n2|
    com_menos = u + v     # r/|n1| = − s/|n2|
    return (
        tuple(float(numero) + 0.0 for numero in com_mais),
        tuple(float(numero) + 0.0 for numero in com_menos),
    )


def bissetriz_interna(a: Ponto, b: Ponto, c: Ponto) -> tuple[float, float, float]:
    """Encontra a bissetriz interna do ângulo do triângulo ABC no vértice A.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    A reta passa por A com vetor diretor w = (versor de AB) + (versor de AC): os dois
    versores têm comprimento 1 e formam um losango, cuja diagonal divide o ângulo ao
    meio (módulo 04, 0409a).

    Parâmetros:
        a: o vértice A, como (x, y), onde fica o ângulo.
        b: o vértice B, como (x, y).
        c: o vértice C, como (x, y).

    Retorna:
        A tupla (a, b, c) da bissetriz interna em A.

    Levanta:
        ValueError: se os três pontos estiverem alinhados (não há triângulo).

    Exemplo:
        >>> bissetriz_interna((0, 0), (6, 0), (0, 8))
        (-1.0, 1.0, 0.0)
    """
    if estao_alinhados(a, b, c):
        raise ValueError(
            "Os três pontos estão alinhados: não formam triângulo, então não há "
            "bissetriz interna."
        )
    w = versor(vetor(a, b)) + versor(vetor(a, c))
    # O "+ 0.0" transforma um −0.0 em 0.0.
    return tuple(numero + 0.0 for numero in reta_por_ponto_e_diretor(a, w))


def incentro(a: Ponto, b: Ponto, c: Ponto) -> np.ndarray:
    """Calcula o incentro I do triângulo ABC: o encontro das bissetrizes internas e o
    centro da circunferência inscrita.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    I é a média dos vértices com pesos iguais aos lados opostos:
    I = (|BC|·A + |AC|·B + |AB|·C) / (|BC| + |AC| + |AB|).

    Parâmetros:
        a: o vértice A, como (x, y).
        b: o vértice B, como (x, y).
        c: o vértice C, como (x, y).

    Retorna:
        O incentro, como array do NumPy.

    Levanta:
        ValueError: se os três pontos estiverem alinhados (não há triângulo).

    Exemplo:
        >>> incentro((0, 0), (6, 0), (0, 8))
        array([2., 2.])
    """
    if estao_alinhados(a, b, c):
        raise ValueError(
            "Os três pontos estão alinhados: não formam triângulo, então não há "
            "incentro."
        )
    pa, pb, pc = _como_ponto_2d(a), _como_ponto_2d(b), _como_ponto_2d(c)
    lado_a, lado_b, lado_c = distancia(pb, pc), distancia(pa, pc), distancia(pa, pb)
    soma = lado_a + lado_b + lado_c
    return (lado_a * pa + lado_b * pb + lado_c * pc) / soma + 0.0


def raio_inscrito(a: Ponto, b: Ponto, c: Ponto) -> float:
    """Calcula o raio da circunferência inscrita no triângulo ABC.

    Deduzida no notebook 06 (Distância de ponto a reta e aplicações).

    É a distância do incentro a qualquer um dos lados (aqui, ao lado AB).

    Parâmetros:
        a: o vértice A, como (x, y).
        b: o vértice B, como (x, y).
        c: o vértice C, como (x, y).

    Retorna:
        O raio inscrito, um número positivo.

    Levanta:
        ValueError: se os três pontos estiverem alinhados (não há triângulo).

    Exemplo:
        >>> raio_inscrito((0, 0), (6, 0), (0, 8))
        2.0
    """
    return distancia_ponto_reta(incentro(a, b, c), reta_por_dois_pontos(a, b))


# --- Inequações, regiões e programação linear (notebook 07) ---
# Uma inequação (a, b, c, sinal) é um semiplano: um dos lados da reta ax + by + c = 0.
# Um sistema (lista de inequações) é a interseção dos semiplanos: uma região convexa.
# Os cantos da região são interseções de pares de fronteiras que satisfazem tudo.
def satisfaz(p: Ponto, inequacao: Inequacao, tolerancia: float = TOLERANCIA) -> bool:
    """Diz se o ponto P satisfaz a inequação ax + by + c sinal 0.

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    É o "ponto-teste": substitui P em ax + by + c e compara o valor com zero. Por
    causa dos erros de arredondamento, um valor a menos de `tolerancia` de zero
    conta como zero (P está na fronteira). Assim, nas desigualdades com igualdade
    (≤, ≥), um ponto da fronteira calculado com pequenos erros é aceito; nas
    estritas (<, >), ele é recusado.

    Parâmetros:
        p: o ponto P, como (x, y).
        inequacao: a tupla (a, b, c, sinal), com sinal "<", "<=", ">" ou ">=".
        tolerancia: quão perto de zero um valor precisa estar para contar como zero.

    Retorna:
        True se P satisfaz a inequação; False caso contrário.

    Levanta:
        ValueError: se a inequação não estiver no formato (a, b, c, sinal).

    Exemplo:
        >>> satisfaz((4, 6), (1, 2, -16, "<="))
        True
        >>> satisfaz((4, 6), (1, 2, -16, "<"))
        False
    """
    a, b, c, sinal = _como_inequacao(inequacao)
    x, y = _como_ponto_2d(p)
    # Não usamos valor_na_reta aqui porque a inequação pode ter a = b = 0 (sem reta).
    valor = a * x + b * y + c
    if sinal == "<":
        return bool(valor < -tolerancia)
    if sinal == "<=":
        return bool(valor <= tolerancia)
    if sinal == ">":
        return bool(valor > tolerancia)
    return bool(valor >= -tolerancia)   # sinal == ">="


def satisfaz_todas(
    p: Ponto, sistema: Sequence[Inequacao], tolerancia: float = TOLERANCIA
) -> bool:
    """Diz se o ponto P satisfaz TODAS as inequações de um sistema.

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    Parâmetros:
        p: o ponto P, como (x, y).
        sistema: a lista de inequações, cada uma como (a, b, c, sinal).
        tolerancia: a mesma de `satisfaz`.

    Retorna:
        True se P satisfaz todas; False se falha em pelo menos uma. Um sistema sem
        inequações é satisfeito por todos os pontos.

    Exemplo:
        >>> satisfaz_todas((2, 3), [(1, 1, -10, "<="), (1, 0, 0, ">=")])
        True
    """
    return all(satisfaz(p, inequacao, tolerancia) for inequacao in sistema)


def ordenar_anti_horario(pontos: Sequence[Ponto]) -> list[np.ndarray]:
    """Ordena pontos no sentido anti-horário, pelo ângulo em volta do centro deles.

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    O "centro" é a média dos pontos (o centroide). Para cada ponto, calculamos com
    math.atan2 o ângulo da direção que vai do centro até ele (notebook 03) e
    ordenamos do menor ângulo para o maior. Funciona para os vértices de um polígono
    CONVEXO (como uma região de inequações), dados em qualquer ordem.

    Parâmetros:
        pontos: a lista de pontos, cada um como (x, y).

    Retorna:
        Uma nova lista com os mesmos pontos (como arrays do NumPy), em ordem
        anti-horária, começando pelo de menor ângulo (entre −180° e 180°).

    Exemplo:
        >>> ordenar_anti_horario([(0, 0), (0, 2), (2, 0), (2, 2)])
        [array([0., 0.]), array([2., 0.]), array([2., 2.]), array([0., 2.])]
    """
    lista = [_como_ponto_2d(ponto) for ponto in pontos]
    if len(lista) < 2:
        return lista
    centro = np.mean(lista, axis=0)
    return sorted(lista, key=lambda ponto: math.atan2(ponto[1] - centro[1],
                                                      ponto[0] - centro[0]))


def vertices_da_regiao(
    sistema: Sequence[Inequacao], tolerancia: float = TOLERANCIA
) -> list[np.ndarray]:
    """Encontra os vértices (cantos) da região de um sistema de inequações.

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    O algoritmo:
    1. para cada par de fronteiras, calcula a interseção (se forem concorrentes);
    2. fica só com as interseções que satisfazem todas as inequações;
    3. remove os repetidos (três fronteiras podem passar pelo mesmo canto);
    4. ordena os vértices no sentido anti-horário (`ordenar_anti_horario`).

    Os vértices ficam nas fronteiras. Por isso, no passo 2, as desigualdades estritas
    (< e >) são testadas como se incluíssem a igualdade: os cantos de uma região
    aberta são os mesmos da região fechada correspondente.

    Atenção: a função só faz sentido para regiões LIMITADAS (polígonos convexos).
    Numa região ilimitada, ela devolve só os cantos que existem, e eles não formam um
    polígono fechado. Use `regiao_limitada` para conferir antes.

    Parâmetros:
        sistema: a lista de inequações, cada uma como (a, b, c, sinal).
        tolerancia: a tolerância dos testes (relativa ao tamanho das coordenadas).

    Retorna:
        A lista de vértices (arrays do NumPy, sem −0.0), em ordem anti-horária. Lista
        vazia se a região for vazia ou não tiver vértices (por exemplo, uma faixa).

    Exemplo:
        >>> vertices_da_regiao([(1, 0, 0, ">="), (0, 1, 0, ">="), (1, 1, -4, "<=")])
        [array([0., 0.]), array([4., 0.]), array([0., 4.])]
    """
    # Versão "fechada" do sistema: < vira <= e > vira >=.
    fechado = [(*_como_inequacao(ineq)[:3], _como_inequacao(ineq)[3][0] + "=")
               for ineq in sistema]
    fronteiras = [ineq[:3] for ineq in fechado if _tem_fronteira(ineq)]
    vertices: list[np.ndarray] = []
    for i in range(len(fronteiras)):
        for j in range(i + 1, len(fronteiras)):
            ponto = intersecao_retas(fronteiras[i], fronteiras[j])
            if ponto is None:
                continue   # fronteiras paralelas ou coincidentes: não há canto
            # A tolerância cresce com o tamanho das coordenadas, porque os erros de
            # arredondamento também crescem.
            escala = 1 + float(np.max(np.abs(ponto)))
            if not satisfaz_todas(ponto, fechado, tolerancia * escala):
                continue   # a interseção cai fora da região
            repetido = any(
                np.allclose(ponto, outro, rtol=0, atol=1e-7 * escala) for outro in vertices
            )
            if not repetido:
                vertices.append(ponto + 0.0)   # o "+ 0.0" troca −0.0 por 0.0
    return [v + 0.0 for v in ordenar_anti_horario(vertices)]


def _vertices_na_caixa(sistema: Sequence[Inequacao], raio: float) -> list[np.ndarray]:
    """Vértices do sistema cortado pela caixa |x| ≤ raio, |y| ≤ raio."""
    caixa = [(1, 0, -raio, "<="), (1, 0, raio, ">="), (0, 1, -raio, "<="),
             (0, 1, raio, ">=")]
    return vertices_da_regiao(list(sistema) + caixa)


def _toca_a_caixa(vertices: Sequence[np.ndarray], raio: float) -> bool:
    """Diz se algum vértice está na borda da caixa |x| ≤ raio, |y| ≤ raio."""
    return any(
        math.isclose(abs(coordenada), raio, rel_tol=1e-9)
        for vertice in vertices for coordenada in vertice
    )


def regiao_limitada(sistema: Sequence[Inequacao], raio: float = 1e6) -> bool:
    """Diz se a região de um sistema de inequações é limitada (cabe numa caixa).

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    O truque: acrescentar ao sistema as quatro inequações de uma caixa enorme,
    |x| ≤ raio e |y| ≤ raio. A região cortada pela caixa é sempre limitada, e os
    vértices dela podem ser calculados. Se algum vértice cair na borda da caixa, é a
    caixa que está segurando a região: a região original era ilimitada.

    Parâmetros:
        sistema: a lista de inequações, cada uma como (a, b, c, sinal).
        raio: metade do lado da caixa. Precisa ser maior que as coordenadas dos
            vértices da região.

    Retorna:
        True se a região é limitada; False se ela se estende para o infinito. Uma
        região vazia conta como limitada (o conjunto vazio cabe em qualquer caixa):
        para saber se ela é vazia, use `vertices_da_regiao`.

    Exemplo:
        >>> regiao_limitada([(1, 0, 0, ">="), (0, 1, 0, ">="), (1, 1, -3, ">=")])
        False
    """
    return not _toca_a_caixa(_vertices_na_caixa(sistema, raio), raio)


def otimizar_linear(
    p: float, q: float, sistema: Sequence[Inequacao], objetivo: str = "max"
) -> dict[str, float | list[np.ndarray]]:
    """Encontra o maior (ou o menor) valor de L = px + qy na região de um sistema.

    Deduzida no notebook 07 (Inequações, regiões e programação linear).

    Pelo teorema fundamental da programação linear, numa região limitada e não vazia
    o ótimo de L é atingido em vértices: basta calcular L em cada vértice e
    comparar. Se a reta de nível px + qy = ótimo for paralela a um lado da região,
    os dois vértices desse lado empatam (e todos os pontos do lado também são
    ótimos).

    Parâmetros:
        p: o coeficiente de x na função objetivo.
        q: o coeficiente de y na função objetivo.
        sistema: a lista de inequações, cada uma como (a, b, c, sinal).
        objetivo: "max" para maximizar ou "min" para minimizar.

    Retorna:
        Um dicionário {"valor": ..., "pontos": [...]}: o valor ótimo de L e a lista
        dos vértices (arrays do NumPy) onde ele é atingido.

    Levanta:
        ValueError: se o objetivo não for "max" nem "min"; se a região for vazia; ou
            se a região for ilimitada (aí o ótimo pode não existir).

    Exemplo:
        >>> otimizar_linear(5, 6, [(1, 1, -10, "<="), (1, 2, -16, "<="),
        ...                        (1, 0, -8, "<="), (1, 0, 0, ">="), (0, 1, 0, ">=")])
        {'valor': 56.0, 'pontos': [array([4., 6.])]}
    """
    if objetivo not in ("max", "min"):
        raise ValueError('O objetivo precisa ser "max" (maximizar) ou "min" (minimizar).')
    raio = 1e6
    na_caixa = _vertices_na_caixa(sistema, raio)
    if not na_caixa:
        raise ValueError("A região é vazia: não há ponto para otimizar.")
    if _toca_a_caixa(na_caixa, raio):
        raise ValueError(
            "A região é ilimitada: o ótimo pode não existir (a reta de nível pode andar "
            "para sempre sem sair da região). Analise o problema com as retas de nível."
        )
    vertices = vertices_da_regiao(sistema)
    valores = [p * v[0] + q * v[1] for v in vertices]
    otimo = max(valores) if objetivo == "max" else min(valores)
    escala = 1 + max(abs(valor) for valor in valores)
    pontos = [v for v, valor in zip(vertices, valores)
              if math.isclose(valor, otimo, abs_tol=1e-9 * escala)]
    return {"valor": float(otimo) + 0.0, "pontos": pontos}


# --- Circunferência (notebook 08) ---
# Uma circunferência é a tupla (centro, raio). A equação reduzida é
# (x − x0)² + (y − y0)² = r², e a geral é x² + y² + Dx + Ey + F = 0, com
# D = −2·x0, E = −2·y0 e F = x0² + y0² − r².
def circunferencia_para_geral(centro: Ponto, raio: float) -> tuple[float, float, float]:
    """Passa da equação reduzida (centro e raio) para a geral, devolvendo (D, E, F).

    Deduzida no notebook 08 (Circunferência: equações).

    Desenvolvendo os quadrados de (x − x0)² + (y − y0)² = r²:
    D = −2·x0, E = −2·y0 e F = x0² + y0² − r².

    Parâmetros:
        centro: o centro (x0, y0).
        raio: o raio (positivo).

    Retorna:
        A tupla (D, E, F).

    Levanta:
        ValueError: se o raio não for positivo.

    Exemplo:
        >>> circunferencia_para_geral((2, -3), 4)
        (-4.0, 6.0, -3.0)
    """
    if raio <= 0:
        raise ValueError("O raio de uma circunferência precisa ser positivo.")
    x0, y0 = (float(coordenada) for coordenada in _como_ponto_2d(centro))
    # O "+ 0.0" transforma um −0.0 em 0.0.
    return (-2 * x0 + 0.0, -2 * y0 + 0.0, x0**2 + y0**2 - raio**2 + 0.0)


def circunferencia_da_geral(
    D: float, E: float, F: float
) -> tuple[tuple[float, float], float]:
    """Encontra o centro e o raio a partir da equação geral x² + y² + Dx + Ey + F = 0.

    Deduzida no notebook 08 (Circunferência: equações).

    Completando quadrados: x0 = −D/2, y0 = −E/2 e r² = x0² + y0² − F. A equação só é
    de uma circunferência quando r² > 0.

    Parâmetros:
        D: o coeficiente de x.
        E: o coeficiente de y.
        F: o termo independente.

    Retorna:
        A tupla (centro, raio), com o centro como tupla (x0, y0).

    Levanta:
        ValueError: se r² = 0 (a equação representa um único ponto, o "centro") ou se
            r² < 0 (a equação representa o conjunto vazio).

    Exemplo:
        >>> circunferencia_da_geral(6, -8, 0)
        ((-3.0, 4.0), 5.0)
    """
    x0, y0 = -D / 2 + 0.0, -E / 2 + 0.0
    r2 = x0**2 + y0**2 - F
    escala = 1 + x0**2 + y0**2 + abs(F)
    if abs(r2) <= TOLERANCIA * escala:
        raise ValueError(
            f"Aqui r² = 0: a equação representa um único ponto, {_formatar_ponto('', (x0, y0))}, "
            "e não uma circunferência."
        )
    if r2 < 0:
        raise ValueError(
            "Aqui r² < 0: nenhum ponto satisfaz a equação (ela representa o conjunto "
            "vazio), porque uma soma de quadrados não pode ser negativa."
        )
    return (x0, y0), math.sqrt(r2)


def classificar_equacao_circunferencia(
    A: float, B: float, C: float, D: float, E: float, F: float,
    tolerancia: float = TOLERANCIA,
) -> str:
    """Diz o que a equação Ax² + Bxy + Cy² + Dx + Ey + F = 0 representa.

    Deduzida no notebook 08 (Circunferência: equações).

    Condições para ser circunferência: A = C ≠ 0, B = 0 e, depois de dividir tudo por
    A, r² = x0² + y0² − F positivo. Com r² = 0 ela é um ponto; com r² < 0, o vazio.

    Parâmetros:
        A, B, C, D, E, F: os coeficientes da equação.
        tolerancia: quão perto de zero um número precisa estar para contar como zero.

    Retorna:
        Exatamente um destes textos: "circunferencia", "ponto", "vazio" ou
        "nao e circunferencia".

    Exemplo:
        >>> classificar_equacao_circunferencia(3, 0, 3, -6, 12, -12)
        'circunferencia'
        >>> classificar_equacao_circunferencia(1, 0, 2, 0, 0, -4)
        'nao e circunferencia'
    """
    if abs(A) <= tolerancia or abs(A - C) > tolerancia or abs(B) > tolerancia:
        return "nao e circunferencia"
    # Dividindo tudo por A, os coeficientes de x² e y² viram 1.
    d, e, f = D / A, E / A, F / A
    x0, y0 = -d / 2, -e / 2
    r2 = x0**2 + y0**2 - f
    escala = 1 + x0**2 + y0**2 + abs(f)
    if r2 > tolerancia * escala:
        return "circunferencia"
    if r2 >= -tolerancia * escala:
        return "ponto"
    return "vazio"


def pertence_a_circunferencia(
    p: Ponto, circ: Circunferencia, tolerancia: float = TOLERANCIA
) -> bool:
    """Diz se o ponto P está SOBRE a circunferência (nem dentro, nem fora).

    Deduzida no notebook 08 (Circunferência: equações).

    Teste: (x_P − x0)² + (y_P − y0)² = r², ou seja, d(P, C) = r. Para saber se um
    ponto está dentro ou fora, veja o notebook 09.

    Parâmetros:
        p: o ponto P, como (x, y).
        circ: a circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância do teste (relativa ao tamanho de r²).

    Retorna:
        True se P está na circunferência; False caso contrário.

    Exemplo:
        >>> pertence_a_circunferencia((1, 2), ((4, -2), 5))
        True
    """
    centro, raio = circ
    x, y = _como_ponto_2d(p)
    x0, y0 = _como_ponto_2d(centro)
    return math.isclose((x - x0) ** 2 + (y - y0) ** 2, raio**2,
                        rel_tol=tolerancia, abs_tol=tolerancia)


def circunferencia_por_diametro(a: Ponto, b: Ponto) -> tuple[tuple[float, ...], float]:
    """Encontra a circunferência que tem AB como diâmetro.

    Deduzida no notebook 08 (Circunferência: equações).

    O centro é o ponto médio de AB, e o raio é metade de d(A, B).

    Parâmetros:
        a: o ponto A, como (x, y).
        b: o ponto B, como (x, y), diferente de A.

    Retorna:
        A tupla (centro, raio).

    Levanta:
        ValueError: se A e B forem o mesmo ponto.

    Exemplo:
        >>> circunferencia_por_diametro((-1, 2), (5, 10))
        ((2.0, 6.0), 5.0)
    """
    pa, pb = _como_ponto_2d(a), _como_ponto_2d(b)
    if _eh_nulo(pb - pa):
        raise ValueError(
            "A e B são o mesmo ponto: não há diâmetro, então não há circunferência."
        )
    return ponto_medio(pa, pb), distancia(pa, pb) / 2


def circunferencia_por_tres_pontos(
    p1: Ponto, p2: Ponto, p3: Ponto
) -> tuple[tuple[float, float], float]:
    """Encontra a circunferência que passa por três pontos não alinhados.

    Deduzida no notebook 08 (Circunferência: equações).

    É a circunferência circunscrita ao triângulo P1P2P3: o centro é o circuncentro,
    a interseção das mediatrizes de dois lados, e o raio é a distância do centro a
    qualquer um dos três pontos.

    Parâmetros:
        p1, p2, p3: os três pontos, cada um como (x, y).

    Retorna:
        A tupla (centro, raio), com o centro como tupla (x0, y0).

    Levanta:
        ValueError: se os três pontos estiverem alinhados (ou se dois forem iguais).

    Exemplo:
        >>> circunferencia_por_tres_pontos((1, 1), (7, 1), (1, 9))
        ((4.0, 5.0), 5.0)
    """
    if estao_alinhados(p1, p2, p3):
        raise ValueError(
            "Os três pontos estão alinhados: nenhuma circunferência passa por eles."
        )
    centro = intersecao_retas(mediatriz(p1, p2), mediatriz(p2, p3))
    return (float(centro[0]), float(centro[1])), distancia(centro, p1)


def ponto_da_circunferencia(circ: Circunferencia, angulo: float) -> np.ndarray:
    """Encontra o ponto da circunferência que corresponde a um ângulo (em GRAUS).

    Deduzida no notebook 08 (Circunferência: equações).

    Equações paramétricas: x = x0 + r·cos t e y = y0 + r·sen t. O ângulo é medido a
    partir da direção do semieixo x positivo, no sentido anti-horário, como no ciclo
    trigonométrico. As funções do math trabalham em radianos: por isso a conversão.

    Parâmetros:
        circ: a circunferência, como a tupla (centro, raio).
        angulo: o ângulo t, em graus.

    Retorna:
        O ponto, como array do NumPy.

    Exemplo:
        >>> ponto_da_circunferencia(((0, 0), 2), 90)   # o "topo" da circunferência
        array([0., 2.])
    """
    centro, raio = circ
    x0, y0 = _como_ponto_2d(centro)
    t = math.radians(angulo)   # graus -> radianos, para o math.cos e o math.sin
    ponto = np.array([x0 + raio * math.cos(t), y0 + raio * math.sin(t)])
    # cos 90° dá 6e-17 no computador, e não 0: arredondamos esses "quase zeros".
    ponto[np.abs(ponto) < TOLERANCIA] = 0.0
    return ponto + 0.0


# --- Posições relativas e tangência (notebook 09) ---
# Quase tudo se decide comparando uma distância com o raio. E substituir um ponto na
# equação geral da circunferência dá a potência do ponto: negativa dentro, zero sobre
# e positiva fora (e, fora, igual ao quadrado do comprimento da tangente).
def potencia_do_ponto(p: Ponto, circ: Circunferencia) -> float:
    """Calcula a potência do ponto P em relação à circunferência.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    pot(P) = (x_P − x0)² + (y_P − y0)² − r² = d(P, C)² − r². É também o valor da
    equação geral x² + y² + Dx + Ey + F no ponto P.

    Parâmetros:
        p: o ponto P, como (x, y).
        circ: a circunferência, como a tupla (centro, raio).

    Retorna:
        A potência: negativa se P é interior, zero se P está sobre a circunferência e
        positiva se P é exterior.

    Exemplo:
        >>> potencia_do_ponto((7, 1), ((0, 0), 5))
        25.0
    """
    centro, raio = circ
    x, y = _como_ponto_2d(p)
    x0, y0 = _como_ponto_2d(centro)
    return float((x - x0) ** 2 + (y - y0) ** 2 - raio**2)


def posicao_ponto_circunferencia(
    p: Ponto, circ: Circunferencia, tolerancia: float = TOLERANCIA
) -> str:
    """Diz se o ponto P é interior, está sobre ou é exterior à circunferência.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Decide pelo sinal da potência: d(P, C)² comparado com r², sem raiz.

    Parâmetros:
        p: o ponto P, como (x, y).
        circ: a circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância para considerar d² igual a r² (relativa ao tamanho
            dos números).

    Retorna:
        Exatamente um destes textos: "interior", "sobre" ou "exterior".

    Exemplo:
        >>> posicao_ponto_circunferencia((3, 3), ((0, 0), 5))
        'interior'
    """
    _, raio = circ
    d2 = potencia_do_ponto(p, circ) + raio**2   # d(P, C)²
    if math.isclose(d2, raio**2, rel_tol=tolerancia, abs_tol=tolerancia):
        return "sobre"
    return "interior" if d2 < raio**2 else "exterior"


def posicao_reta_circunferencia(
    reta: Reta, circ: Circunferencia, tolerancia: float = TOLERANCIA
) -> str:
    """Diz se a reta é secante, tangente ou exterior à circunferência.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Compara a distância d do centro à reta (notebook 06) com o raio:
    d < r secante, d = r tangente, d > r exterior.

    Parâmetros:
        reta: a tupla (a, b, c) da reta ax + by + c = 0.
        circ: a circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância para considerar d igual a r.

    Retorna:
        Exatamente um destes textos: "secante", "tangente" ou "exterior".

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> posicao_reta_circunferencia((3, 4, -25), ((0, 0), 5))
        'tangente'
    """
    centro, raio = circ
    d = distancia_ponto_reta(centro, reta)
    if math.isclose(d, raio, rel_tol=tolerancia, abs_tol=tolerancia):
        return "tangente"
    return "secante" if d < raio else "exterior"


def intersecao_reta_circunferencia(
    reta: Reta, circ: Circunferencia, tolerancia: float = TOLERANCIA
) -> list[np.ndarray]:
    """Encontra os pontos comuns de uma reta e de uma circunferência.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Substitui as equações paramétricas da reta, P = P0 + t·v (notebook 04), na
    equação reduzida da circunferência. Como (x − x0)² + (y − y0)² = |P − C|², sai
    uma equação do 2º grau em t:
        (v·v)·t² + 2·v·(P0 − C)·t + (|P0 − C|² − r²) = 0.
    Esse jeito funciona com qualquer reta, inclusive as verticais. O número de raízes
    é decidido pela distância do centro à reta (o mesmo que o sinal do Δ), para que
    uma reta tangente dê sempre um único ponto, apesar dos arredondamentos.

    Parâmetros:
        reta: a tupla (a, b, c) da reta ax + by + c = 0.
        circ: a circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância para considerar a reta tangente.

    Retorna:
        Uma lista com 0 (exterior), 1 (tangente) ou 2 (secante) pontos, cada um como
        array do NumPy.

    Levanta:
        ValueError: se a = 0 e b = 0 (a equação não representa uma reta).

    Exemplo:
        >>> intersecao_reta_circunferencia((1, -1, -1), ((0, 0), 5))
        [array([-3., -4.]), array([4., 3.])]
    """
    centro, raio = circ
    c = _como_ponto_2d(centro)
    posicao = posicao_reta_circunferencia(reta, circ, tolerancia)
    if posicao == "exterior":
        return []
    if posicao == "tangente":
        # O único ponto comum é o pé da perpendicular baixada do centro (notebook 06).
        return [pe_da_perpendicular(c, reta) + 0.0]
    p0 = ponto_da_reta(reta)
    v = vetor_diretor(reta)
    w = p0 - c
    a2 = float(np.dot(v, v))             # coeficiente de t²
    a1 = 2 * float(np.dot(v, w))         # coeficiente de t
    a0 = float(np.dot(w, w)) - raio**2   # termo independente
    delta = max(a1**2 - 4 * a2 * a0, 0.0)
    raizes = sorted([(-a1 - math.sqrt(delta)) / (2 * a2),
                     (-a1 + math.sqrt(delta)) / (2 * a2)])
    pontos = [p0 + t * v for t in raizes]
    # Ordena os pontos da esquerda para a direita (e de baixo para cima), e troca os
    # "quase zeros" (como 1e-16) por zero.
    pontos.sort(key=lambda ponto: (round(ponto[0], 9), round(ponto[1], 9)))
    for ponto in pontos:
        ponto[np.abs(ponto) < TOLERANCIA] = 0.0
    return [ponto + 0.0 for ponto in pontos]


def tangente_no_ponto(p: Ponto, circ: Circunferencia) -> tuple[float, float, float]:
    """Encontra a reta tangente à circunferência no ponto P (que está nela).

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    A tangente é perpendicular ao raio CP, então CP é um vetor normal dela:
    (x_P − x0)(x − x_P) + (y_P − y0)(y − y_P) = 0.

    Parâmetros:
        p: o ponto de tangência P, como (x, y), sobre a circunferência.
        circ: a circunferência, como a tupla (centro, raio).

    Retorna:
        A tupla (a, b, c) da tangente.

    Levanta:
        ValueError: se P não estiver sobre a circunferência.

    Exemplo:
        >>> tangente_no_ponto((3, 4), ((0, 0), 5))
        (3.0, 4.0, -25.0)
    """
    if not pertence_a_circunferencia(p, circ):
        raise ValueError(
            f"O ponto {_formatar_ponto('P', p)} não está sobre a circunferência: só "
            "existe tangente NUM ponto da circunferência. Para um ponto de fora, use "
            "tangentes_por_ponto."
        )
    centro, _ = circ
    normal = _como_ponto_2d(p) - _como_ponto_2d(centro)   # o vetor CP
    return reta_por_ponto_e_normal(p, normal)


def tangentes_por_ponto(
    p: Ponto, circ: Circunferencia
) -> list[tuple[float, float, float]]:
    """Encontra as retas tangentes à circunferência que passam pelo ponto P.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    - P interior: nenhuma tangente (toda reta por P é secante);
    - P sobre a circunferência: uma, a tangente em P;
    - P exterior: duas. Os pontos de tangência T fazem o ângulo CTP ser reto, então
      estão na circunferência de diâmetro CP; eles são as interseções dela com a
      circunferência dada (pelo eixo radical).

    Parâmetros:
        p: o ponto P, como (x, y).
        circ: a circunferência, como a tupla (centro, raio).

    Retorna:
        Uma lista com 0, 1 ou 2 retas, cada uma como a tupla (a, b, c).

    Exemplo:
        >>> tangentes_por_ponto((7, 1), ((0, 0), 5))
        [(3.0, 4.0, -25.0), (4.0, -3.0, -25.0)]
    """
    posicao = posicao_ponto_circunferencia(p, circ)
    if posicao == "interior":
        return []
    if posicao == "sobre":
        return [tangente_no_ponto(p, circ)]
    centro, _ = circ
    diametro_cp = circunferencia_por_diametro(centro, p)
    pontos_t = intersecao_circunferencias(circ, diametro_cp)
    normais = [t - _como_ponto_2d(centro) for t in pontos_t]   # os raios CT
    return [reta_por_ponto_e_normal(t, n) for t, n in zip(pontos_t, normais)]


def tangentes_com_direcao(
    normal: Ponto, circ: Circunferencia
) -> list[tuple[float, float, float]]:
    """Encontra as duas retas tangentes à circunferência que têm o vetor normal dado.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    As retas com normal (a, b) formam o feixe de paralelas ax + by + k = 0
    (notebook 05). Ser tangente é ter distância r ao centro:
    |a·x0 + b·y0 + k| / √(a² + b²) = r, ou seja, k = −(a·x0 + b·y0) ± r·√(a² + b²).

    Parâmetros:
        normal: o vetor normal (a, b) das retas procuradas.
        circ: a circunferência, como a tupla (centro, raio).

    Retorna:
        Uma lista com as duas tangentes, cada uma como a tupla (a, b, c).

    Levanta:
        ValueError: se o vetor normal for nulo.

    Exemplo:
        >>> tangentes_com_direcao((3, 4), ((0, 0), 5))
        [(3.0, 4.0, -25.0), (3.0, 4.0, 25.0)]
    """
    n = _como_ponto_2d(normal)
    if _eh_nulo(n):
        raise ValueError(
            "O vetor normal (0, 0) não indica nenhuma direção: escolha um vetor não nulo."
        )
    centro, raio = circ
    a, b = float(n[0]), float(n[1])
    x0, y0 = (float(coordenada) for coordenada in _como_ponto_2d(centro))
    meio = -(a * x0 + b * y0)               # o k da reta do feixe que passa pelo centro
    afastamento = raio * math.hypot(a, b)   # quanto o k muda para andar r
    return [(a, b, meio - afastamento + 0.0), (a, b, meio + afastamento + 0.0)]


def posicao_duas_circunferencias(
    c1: Circunferencia, c2: Circunferencia, tolerancia: float = TOLERANCIA
) -> str:
    """Diz qual é a posição relativa de duas circunferências.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Compara a distância d entre os centros com a soma r1 + r2 e com a diferença
    |r1 − r2| dos raios.

    Parâmetros:
        c1: a primeira circunferência, como a tupla (centro, raio).
        c2: a segunda circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância para considerar dois comprimentos iguais.

    Retorna:
        Exatamente um destes textos: "exteriores", "tangentes exteriormente",
        "secantes", "tangentes interiormente", "interiores", "concentricas" ou
        "coincidentes".

    Exemplo:
        >>> posicao_duas_circunferencias(((0, 0), 5), ((8, 6), 5))
        'tangentes exteriormente'
    """
    (centro1, r1), (centro2, r2) = c1, c2
    d = distancia(_como_ponto_2d(centro1), _como_ponto_2d(centro2))

    def iguais(u: float, v: float) -> bool:
        return math.isclose(u, v, rel_tol=tolerancia, abs_tol=tolerancia)

    if iguais(d, 0):
        return "coincidentes" if iguais(r1, r2) else "concentricas"
    soma, diferenca = r1 + r2, abs(r1 - r2)
    if iguais(d, soma):
        return "tangentes exteriormente"
    if d > soma:
        return "exteriores"
    if iguais(d, diferenca):
        return "tangentes interiormente"
    if d < diferenca:
        return "interiores"
    return "secantes"


def eixo_radical(c1: Circunferencia, c2: Circunferencia) -> tuple[float, float, float]:
    """Encontra o eixo radical de duas circunferências não concêntricas.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Subtraindo as equações gerais, x² e y² somem:
    (D1 − D2)·x + (E1 − E2)·y + (F1 − F2) = 0. É a reta dos pontos com a mesma
    potência em relação às duas circunferências; ela é perpendicular à reta dos
    centros e passa pelos pontos comuns (quando existem).

    Parâmetros:
        c1: a primeira circunferência, como a tupla (centro, raio).
        c2: a segunda circunferência, como a tupla (centro, raio).

    Retorna:
        A tupla (a, b, c) do eixo radical.

    Levanta:
        ValueError: se as circunferências tiverem o mesmo centro.

    Exemplo:
        >>> eixo_radical(((0, 0), 5), ((6, 0), math.sqrt(13)))
        (12.0, 0.0, -48.0)
    """
    (centro1, r1), (centro2, r2) = c1, c2
    if _eh_nulo(_como_ponto_2d(centro1) - _como_ponto_2d(centro2)):
        raise ValueError(
            "As circunferências têm o mesmo centro (são concêntricas ou coincidentes): "
            "subtraindo as equações não sobra uma reta, e não existe eixo radical."
        )
    D1, E1, F1 = circunferencia_para_geral(centro1, r1)
    D2, E2, F2 = circunferencia_para_geral(centro2, r2)
    return (D1 - D2 + 0.0, E1 - E2 + 0.0, F1 - F2 + 0.0)


def intersecao_circunferencias(
    c1: Circunferencia, c2: Circunferencia, tolerancia: float = TOLERANCIA
) -> list[np.ndarray]:
    """Encontra os pontos comuns de duas circunferências.

    Deduzida no notebook 09 (Posições relativas e tangência na circunferência).

    Os pontos comuns estão no eixo radical; então basta cruzar o eixo radical com uma
    das circunferências (um problema de reta e circunferência).

    Parâmetros:
        c1: a primeira circunferência, como a tupla (centro, raio).
        c2: a segunda circunferência, como a tupla (centro, raio).
        tolerancia: a tolerância para considerar o eixo radical tangente.

    Retorna:
        Uma lista com 0, 1 ou 2 pontos, cada um como array do NumPy. Concêntricas
        (de raios diferentes) não têm ponto comum: lista vazia.

    Levanta:
        ValueError: se as circunferências forem coincidentes (infinitos pontos comuns).

    Exemplo:
        >>> intersecao_circunferencias(((0, 0), 5), ((8, 6), 5))
        [array([4., 3.])]
    """
    posicao = posicao_duas_circunferencias(c1, c2, tolerancia)
    if posicao == "coincidentes":
        raise ValueError(
            "As duas circunferências são a mesma: elas têm infinitos pontos comuns."
        )
    if posicao == "concentricas":
        return []
    return intersecao_reta_circunferencia(eixo_radical(c1, c2), c1, tolerancia)


# --- Cônicas: seções do cone (notebook 10) ---
# O cone duplo tem o vértice na origem e o eixo vertical (eixo z). Tudo é feito na
# seção meridiana, o plano xz: as geratrizes viram as retas z = ±x / tg α, o plano de
# corte (perpendicular ao plano xz) vira uma reta, o "traço" (a, b, c) da equação
# ax + bz + c = 0, e cada esfera de Dandelin vira uma circunferência com centro no
# eixo z. Ângulos em graus: α é a semiabertura (entre o eixo e as geratrizes) e i é a
# inclinação do plano de corte em relação à horizontal.
def _conferir_semiabertura(semiabertura: float) -> None:
    """Confere que a semiabertura do cone está entre 0° e 90° (sem incluir)."""
    if not 0 < semiabertura < 90:
        raise ValueError(
            "A semiabertura do cone (o ângulo entre o eixo e as geratrizes) precisa "
            "estar entre 0° e 90°."
        )


def classificar_secao_conica(
    semiabertura: float,
    inclinacao: float,
    passa_pelo_vertice: bool = False,
    tolerancia: float = TOLERANCIA,
) -> str:
    """Diz que curva aparece quando um plano corta um cone duplo.

    Deduzida no notebook 10 (Cônicas: seções do cone).

    As geratrizes formam o ângulo 90° − α com a horizontal. O plano, de inclinação i,
    é comparado com elas:
    - plano fora do vértice: i = 0 circunferência; 0 < i < 90° − α elipse;
      i = 90° − α parábola; i > 90° − α hipérbole;
    - plano pelo vértice (cônicas degeneradas): i < 90° − α ponto; i = 90° − α reta
      (uma geratriz); i > 90° − α par de retas.

    Parâmetros:
        semiabertura: a semiabertura α do cone, em graus (entre 0° e 90°).
        inclinacao: a inclinação i do plano em relação à horizontal, em graus (de 0°
            a 90°).
        passa_pelo_vertice: se True, o plano passa pelo vértice do cone.
        tolerancia: a tolerância (em graus) para considerar dois ângulos iguais.

    Retorna:
        Exatamente um destes textos: "circunferencia", "elipse", "parabola",
        "hiperbole", "ponto", "reta" ou "par de retas".

    Levanta:
        ValueError: se a semiabertura não estiver entre 0° e 90°, ou a inclinação
            entre 0° e 90°.

    Exemplo:
        >>> classificar_secao_conica(30, 40)
        'elipse'
        >>> classificar_secao_conica(30, 80, passa_pelo_vertice=True)
        'par de retas'
    """
    _conferir_semiabertura(semiabertura)
    if not -tolerancia <= inclinacao <= 90 + tolerancia:
        raise ValueError("A inclinação do plano precisa estar entre 0° e 90°.")
    limite = 90 - semiabertura   # o ângulo das geratrizes com a horizontal
    igual_ao_limite = math.isclose(inclinacao, limite, abs_tol=tolerancia)
    if passa_pelo_vertice:
        if igual_ao_limite:
            return "reta"
        return "ponto" if inclinacao < limite else "par de retas"
    if math.isclose(inclinacao, 0, abs_tol=tolerancia):
        return "circunferencia"
    if igual_ao_limite:
        return "parabola"
    return "elipse" if inclinacao < limite else "hiperbole"


def excentricidade_da_secao(semiabertura: float, inclinacao: float) -> float:
    """Calcula a excentricidade da cônica obtida cortando um cone por um plano.

    Deduzida no notebook 10 (Cônicas: seções do cone).

    e = sen i / cos α. Vale 0 na circunferência, fica entre 0 e 1 na elipse, é 1 na
    parábola e passa de 1 na hipérbole.

    Parâmetros:
        semiabertura: a semiabertura α do cone, em graus (entre 0° e 90°).
        inclinacao: a inclinação i do plano em relação à horizontal, em graus.

    Retorna:
        A excentricidade e, um número maior ou igual a zero.

    Levanta:
        ValueError: se a semiabertura não estiver entre 0° e 90°.

    Exemplo:
        >>> round(excentricidade_da_secao(30, 60), 9)
        1.0
    """
    _conferir_semiabertura(semiabertura)
    # O math trabalha em radianos: convertemos os ângulos dados em graus.
    seno_i = math.sin(math.radians(inclinacao))
    return abs(seno_i) / math.cos(math.radians(semiabertura))


def esferas_de_dandelin(semiabertura: float, traco: Reta) -> list[dict]:
    """Encontra as esferas de Dandelin de uma seção cônica, na seção meridiana.

    Deduzida no notebook 10 (Cônicas: seções do cone).

    Uma esfera de centro (0, z0) no eixo é tangente às geratrizes quando o raio é a
    distância do centro até elas, r = |z0|·sen α, e é tangente ao plano de corte
    quando a distância do centro ao traço também é r (notebook 09). Isso dá
    |b·z0 + c| = |z0|·sen α·√(a² + b²), com duas soluções na elipse e na hipérbole e
    uma só na parábola. O foco é o pé da perpendicular do centro sobre o traço; a
    circunferência de contato com o cone fica na altura z0·cos² α, e o ponto da
    diretriz é onde o traço cruza essa altura.

    Parâmetros:
        semiabertura: a semiabertura α do cone, em graus (entre 0° e 90°).
        traco: o traço do plano de corte, como a tupla (a, b, c) da reta
            ax + bz + c = 0 do plano xz.

    Retorna:
        Uma lista de dicionários, um por esfera, em ordem crescente da altura do
        centro, com as chaves "centro" (o ponto (0, z0)), "raio", "foco" e
        "ponto_da_diretriz" (None quando o traço é horizontal: a circunferência não
        tem diretriz). Os pontos são arrays do NumPy, escritos como (x, z).

    Levanta:
        ValueError: se o traço passar pelo vértice (a origem), ou se a semiabertura
            não estiver entre 0° e 90°.

    Exemplo:
        >>> alfa = math.degrees(math.atan(0.5))
        >>> [e["centro"] for e in esferas_de_dandelin(alfa, (1, -2, 12))]
        [array([0., 4.]), array([ 0., 12.])]
    """
    _conferir_semiabertura(semiabertura)
    a, b, c = _como_reta(traco)
    if abs(c) < TOLERANCIA:
        raise ValueError(
            "O traço passa pelo vértice do cone: a seção é degenerada (um ponto, uma "
            "reta ou um par de retas) e não tem esferas de Dandelin."
        )
    alfa = math.radians(semiabertura)   # o math trabalha em radianos
    k = math.sin(alfa) * math.hypot(a, b)
    esferas = []
    # |b·z0 + c| = k·|z0| quer dizer b·z0 + c = k·z0 ou b·z0 + c = −k·z0.
    for sinal in (1, -1):
        denominador = b - sinal * k
        if abs(denominador) < TOLERANCIA * max(1.0, abs(b), k):
            continue   # plano paralelo a uma geratriz: essa esfera não existe
        z0 = -c / denominador
        centro = np.array([0.0, z0])
        altura_do_contato = z0 * math.cos(alfa) ** 2
        if abs(a) < TOLERANCIA:
            ponto_da_diretriz = None   # traço horizontal: circunferência, sem diretriz
        else:
            ponto_da_diretriz = np.array([-(b * altura_do_contato + c) / a,
                                          altura_do_contato])
        esferas.append({
            "centro": centro,
            "raio": abs(z0) * math.sin(alfa),
            "foco": pe_da_perpendicular(centro, (a, b, c)),
            "ponto_da_diretriz": ponto_da_diretriz,
        })
    esferas.sort(key=lambda esfera: esfera["centro"][1])
    return esferas


# --- Elipse (notebook 11) ---
# A elipse (centro, a, b, eixo) tem os focos sobre o eixo maior, a uma distância c do
# centro, com a² = b² + c². A equação reduzida é (x − x0)²/a² + (y − y0)²/b² = 1 (com
# a² e b² trocados de lugar quando o eixo maior é vertical), e o lado esquerdo dela
# decide se um ponto está dentro (< 1), sobre (= 1) ou fora (> 1).
def elementos_da_elipse(elipse: Elipse) -> dict:
    """Calcula os elementos da elipse: semieixos, c, excentricidade, focos e vértices.

    Deduzida no notebook 11 (Elipse).

    c = √(a² − b²) e e = c / a. Os focos e os vértices A1, A2 ficam sobre o eixo
    maior; B1, B2, sobre o eixo menor. Numa circunferência (a = b), c = 0: os dois
    focos coincidem com o centro e e = 0.

    Parâmetros:
        elipse: a tupla (centro, a, b, eixo).

    Retorna:
        Um dicionário com as chaves "a", "b", "c", "e", "centro", "focos" (dois
        pontos), "vertices_maior" (A1 e A2) e "vertices_menor" (B1 e B2). Os pontos
        são tuplas (x, y), primeiro o de menor coordenada no eixo correspondente.

    Levanta:
        ValueError: se a ou b não forem positivos, se a < b ou se o eixo não for
            "x" nem "y".

    Exemplo:
        >>> elementos_da_elipse(((0, 0), 5, 3, "x"))["focos"]
        ((-4.0, 0.0), (4.0, 0.0))
    """
    centro, a, b, eixo = _como_elipse(elipse)
    c = math.sqrt(max(a**2 - b**2, 0.0))   # o max evita a raiz de um "−0,0000001"
    x0, y0 = float(centro[0]), float(centro[1])

    def nos_dois_lados(distancia_ao_centro: float, no_eixo_x: bool) -> tuple:
        """Os dois pontos a essa distância do centro, na horizontal ou na vertical."""
        if no_eixo_x:
            return ((x0 - distancia_ao_centro + 0.0, y0 + 0.0),
                    (x0 + distancia_ao_centro + 0.0, y0 + 0.0))
        return ((x0 + 0.0, y0 - distancia_ao_centro + 0.0),
                (x0 + 0.0, y0 + distancia_ao_centro + 0.0))

    maior_na_horizontal = eixo == "x"
    return {
        "a": a,
        "b": b,
        "c": c,
        "e": c / a,
        "centro": (x0 + 0.0, y0 + 0.0),
        "focos": nos_dois_lados(c, maior_na_horizontal),
        "vertices_maior": nos_dois_lados(a, maior_na_horizontal),
        "vertices_menor": nos_dois_lados(b, not maior_na_horizontal),
    }


def elipse_por_focos(f1: Ponto, f2: Ponto, a: float) -> tuple:
    """Encontra a elipse de focos F1 e F2 e semieixo maior a (a soma PF1 + PF2 é 2a).

    Deduzida no notebook 11 (Elipse).

    O centro é o ponto médio dos focos, c é metade da distância entre eles e
    b = √(a² − c²). O eixo maior fica na reta dos focos.

    Parâmetros:
        f1, f2: os focos, como (x, y), numa mesma horizontal ou numa mesma vertical
            (focos iguais dão uma circunferência).
        a: o semieixo maior (metade do "barbante" do jardineiro).

    Retorna:
        A tupla (centro, a, b, eixo) da elipse.

    Levanta:
        ValueError: se os focos não estiverem numa mesma horizontal ou vertical (a
            elipse seria girada), ou se 2a não for maior que a distância entre os
            focos.

    Exemplo:
        >>> elipse_por_focos((-4, 0), (4, 0), 5)
        ((0.0, 0.0), 5.0, 3.0, 'x')
    """
    p1, p2 = _como_ponto_2d(f1), _como_ponto_2d(f2)
    mesma_horizontal = math.isclose(p1[1], p2[1], abs_tol=TOLERANCIA)
    mesma_vertical = math.isclose(p1[0], p2[0], abs_tol=TOLERANCIA)
    if not (mesma_horizontal or mesma_vertical):
        raise ValueError(
            "Focos fora de uma reta horizontal ou vertical: a elipse é girada "
            "(notebook 14)."
        )
    distancia_focal = distancia(p1, p2)   # 2c
    if 2 * a <= distancia_focal + TOLERANCIA and distancia_focal > TOLERANCIA:
        raise ValueError(
            f"O barbante é curto demais: 2a = {_formatar_numero(2 * a)} precisa ser "
            f"maior que a distância entre os focos, {_formatar_numero(distancia_focal)}."
        )
    if a <= 0:
        raise ValueError("O semieixo maior a precisa ser positivo.")
    c = distancia_focal / 2
    b = math.sqrt(a**2 - c**2)
    centro = (p1 + p2) / 2
    # Focos na mesma horizontal (ou iguais): eixo maior horizontal.
    eixo = "x" if mesma_horizontal else "y"
    return (float(centro[0]) + 0.0, float(centro[1]) + 0.0), float(a), b, eixo


def valor_na_elipse(p: Ponto, elipse: Elipse) -> float:
    """Calcula o lado esquerdo da equação reduzida da elipse no ponto P.

    Deduzida no notebook 11 (Elipse).

    Com o eixo maior horizontal: (x_P − x0)²/a² + (y_P − y0)²/b² (com a² e b²
    trocados quando o eixo maior é vertical).

    Parâmetros:
        p: o ponto P, como (x, y).
        elipse: a tupla (centro, a, b, eixo).

    Retorna:
        O valor: menor que 1 dentro, 1 sobre a elipse e maior que 1 fora.

    Exemplo:
        >>> round(valor_na_elipse((2, 1), ((0, 0), 3, 2, "x")), 4)
        0.6944
    """
    centro, _, _, _ = _como_elipse(elipse)
    horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    x, y = _como_ponto_2d(p)
    return float((x - centro[0]) ** 2 / horizontal**2
                 + (y - centro[1]) ** 2 / vertical**2)


def posicao_ponto_elipse(
    p: Ponto, elipse: Elipse, tolerancia: float = TOLERANCIA
) -> str:
    """Diz se o ponto P é interior, está sobre ou é exterior à elipse.

    Deduzida no notebook 11 (Elipse).

    Compara o lado esquerdo da equação reduzida (`valor_na_elipse`) com 1.

    Parâmetros:
        p: o ponto P, como (x, y).
        elipse: a tupla (centro, a, b, eixo).
        tolerancia: a tolerância para considerar o valor igual a 1.

    Retorna:
        Exatamente um destes textos: "interior", "sobre" ou "exterior".

    Exemplo:
        >>> posicao_ponto_elipse((3, 0), ((0, 0), 3, 2, "x"))
        'sobre'
    """
    valor = valor_na_elipse(p, elipse)
    if math.isclose(valor, 1, rel_tol=tolerancia, abs_tol=tolerancia):
        return "sobre"
    return "interior" if valor < 1 else "exterior"


def ponto_da_elipse(elipse: Elipse, angulo: float) -> np.ndarray:
    """Encontra o ponto da elipse que corresponde ao parâmetro t (em GRAUS).

    Deduzida no notebook 11 (Elipse).

    Equações paramétricas (eixo maior horizontal): x = x0 + a·cos t e
    y = y0 + b·sen t. Atenção: t NÃO é o ângulo que o ponto faz com o eixo x; é o
    ângulo do ponto da circunferência de raio a "antes do achatamento". As funções
    do math trabalham em radianos: por isso a conversão.

    Parâmetros:
        elipse: a tupla (centro, a, b, eixo).
        angulo: o parâmetro t, em graus.

    Retorna:
        O ponto, como array do NumPy.

    Exemplo:
        >>> ponto_da_elipse(((0, 0), 5, 3, "x"), 90)
        array([0., 3.])
    """
    centro, _, _, _ = _como_elipse(elipse)
    horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    t = math.radians(angulo)   # graus -> radianos, para o math.cos e o math.sin
    ponto = np.array([centro[0] + horizontal * math.cos(t),
                      centro[1] + vertical * math.sin(t)])
    # cos 90° dá 6e-17 no computador, e não 0: arredondamos esses "quase zeros".
    ponto[np.abs(ponto) < TOLERANCIA] = 0.0
    return ponto + 0.0


def tangente_a_elipse(p: Ponto, elipse: Elipse) -> tuple[float, float, float]:
    """Encontra a reta tangente à elipse no ponto P (que está nela).

    Deduzida no notebook 11 (Elipse).

    Na equação reduzida, troca-se (x − x0)² por (x_P − x0)(x − x0) e (y − y0)² por
    (y_P − y0)(y − y0): com o centro na origem e o eixo maior horizontal,
    x_P·x/a² + y_P·y/b² = 1.

    Parâmetros:
        p: o ponto de tangência P, como (x, y), sobre a elipse.
        elipse: a tupla (centro, a, b, eixo).

    Retorna:
        A tupla (a, b, c) da tangente (cuidado: estes a, b, c são os coeficientes da
        reta, não os da elipse).

    Levanta:
        ValueError: se P não estiver sobre a elipse.

    Exemplo:
        >>> tangente_a_elipse((4, 1.8), ((0, 0), 5, 3, "x"))   # 4x + 5y − 25 = 0
        (0.16, 0.2, -1.0)
    """
    if posicao_ponto_elipse(p, elipse, tolerancia=1e-7) != "sobre":
        raise ValueError(
            f"O ponto {_formatar_ponto('P', p)} não está sobre a elipse: só existe "
            "tangente NUM ponto da elipse."
        )
    centro, _, _, _ = _como_elipse(elipse)
    horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(elipse)
    x, y = _como_ponto_2d(p)
    x0, y0 = centro
    coef_x = (x - x0) / horizontal**2
    coef_y = (y - y0) / vertical**2
    # coef_x·(x − x0) + coef_y·(y − y0) − 1 = 0, com os parênteses desenvolvidos
    termo = -coef_x * x0 - coef_y * y0 - 1
    return (round(float(coef_x), 12) + 0.0, round(float(coef_y), 12) + 0.0,
            round(float(termo), 12) + 0.0)


def area_elipse(elipse: Elipse) -> float:
    """Calcula a área da elipse: π·a·b.

    Deduzida no notebook 11 (Elipse).

    A elipse é a circunferência de raio a achatada pelo fator b/a, e a área fica
    multiplicada pelo mesmo fator: π·a²·(b/a) = π·a·b.

    Parâmetros:
        elipse: a tupla (centro, a, b, eixo).

    Retorna:
        A área.

    Exemplo:
        >>> round(area_elipse(((0, 0), 4, 3, "x")), 4)   # 12π
        37.6991
    """
    _, a, b, _ = _como_elipse(elipse)
    return math.pi * a * b


# --- Hipérbole (notebook 12) ---
# A hipérbole (centro, a, b, eixo) tem os focos sobre o eixo real, a uma distância c do
# centro, com c² = a² + b². A equação reduzida é (x − x0)²/a² − (y − y0)²/b² = 1 (com x
# e y trocados de papel quando o eixo real é vertical), e o lado esquerdo dela decide se
# um ponto está entre os ramos (< 1), sobre (= 1) ou na região de um dos focos (> 1).
def assintotas(hiperbole: Hiperbole) -> tuple[tuple[float, float, float], ...]:
    """Encontra as duas assíntotas da hipérbole, como retas (a, b, c).

    Deduzida no notebook 12 (Hipérbole).

    Com o eixo real horizontal: y − y0 = ±(b/a)(x − x0), ou seja,
    b(x − x0) − a(y − y0) = 0 e b(x − x0) + a(y − y0) = 0. Com o eixo real vertical:
    y − y0 = ±(a/b)(x − x0). São as retas das diagonais do retângulo fundamental.

    Parâmetros:
        hiperbole: a tupla (centro, a, b, eixo).

    Retorna:
        Uma tupla com as duas retas (a, b, c) (cuidado: estes a, b, c são os
        coeficientes das retas, não os da hipérbole); primeiro a de inclinação
        positiva.

    Exemplo:
        >>> assintotas(((0, 0), 4, 3, "x"))   # 3x − 4y = 0 e 3x + 4y = 0
        ((3.0, -4.0, 0.0), (3.0, 4.0, 0.0))
    """
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    x0, y0 = float(centro[0]), float(centro[1])
    # Na forma p(x − x0) ∓ q(y − y0) = 0, a inclinação das assíntotas é ±p/q.
    p, q = (b, a) if eixo == "x" else (a, b)
    return ((p, -q, -p * x0 + q * y0 + 0.0), (p, q, -p * x0 - q * y0 + 0.0))


def elementos_da_hiperbole(hiperbole: Hiperbole) -> dict:
    """Calcula os elementos da hipérbole: semieixos, c, excentricidade, focos, vértices
    e assíntotas.

    Deduzida no notebook 12 (Hipérbole).

    c = √(a² + b²) e e = c / a (sempre maior que 1). Os focos e os vértices A1, A2
    ficam sobre o eixo real.

    Parâmetros:
        hiperbole: a tupla (centro, a, b, eixo).

    Retorna:
        Um dicionário com as chaves "a", "b", "c", "e", "centro", "focos" (dois
        pontos), "vertices" (A1 e A2) e "assintotas" (duas retas (a, b, c)). Os pontos
        são tuplas (x, y), primeiro o de menor coordenada no eixo real.

    Levanta:
        ValueError: se a ou b não forem positivos ou se o eixo não for "x" nem "y".

    Exemplo:
        >>> elementos_da_hiperbole(((0, 0), 4, 3, "x"))["focos"]
        ((-5.0, 0.0), (5.0, 0.0))
    """
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    c = math.sqrt(a**2 + b**2)
    x0, y0 = float(centro[0]), float(centro[1])

    def nos_dois_lados(distancia_ao_centro: float) -> tuple:
        """Os dois pontos a essa distância do centro, sobre o eixo real."""
        if eixo == "x":
            return ((x0 - distancia_ao_centro + 0.0, y0 + 0.0),
                    (x0 + distancia_ao_centro + 0.0, y0 + 0.0))
        return ((x0 + 0.0, y0 - distancia_ao_centro + 0.0),
                (x0 + 0.0, y0 + distancia_ao_centro + 0.0))

    return {
        "a": a,
        "b": b,
        "c": c,
        "e": c / a,
        "centro": (x0 + 0.0, y0 + 0.0),
        "focos": nos_dois_lados(c),
        "vertices": nos_dois_lados(a),
        "assintotas": assintotas(hiperbole),
    }


def hiperbole_por_focos(f1: Ponto, f2: Ponto, a: float) -> tuple:
    """Encontra a hipérbole de focos F1 e F2 e semieixo real a (|PF1 − PF2| = 2a).

    Deduzida no notebook 12 (Hipérbole).

    O centro é o ponto médio dos focos, c é metade da distância entre eles e
    b = √(c² − a²). O eixo real fica na reta dos focos.

    Parâmetros:
        f1, f2: os focos, como (x, y), distintos e numa mesma horizontal ou numa
            mesma vertical.
        a: o semieixo real (metade da diferença constante das distâncias).

    Retorna:
        A tupla (centro, a, b, eixo) da hipérbole.

    Levanta:
        ValueError: se os focos forem iguais ou não estiverem numa mesma horizontal
            ou vertical (a hipérbole seria girada), se a não for positivo, ou se 2a
            não for menor que a distância entre os focos.

    Exemplo:
        >>> hiperbole_por_focos((-13, 0), (13, 0), 5)
        ((0.0, 0.0), 5.0, 12.0, 'x')
    """
    p1, p2 = _como_ponto_2d(f1), _como_ponto_2d(f2)
    distancia_focal = distancia(p1, p2)   # 2c
    if distancia_focal < TOLERANCIA:
        raise ValueError("Os dois focos de uma hipérbole precisam ser pontos distintos.")
    mesma_horizontal = math.isclose(p1[1], p2[1], abs_tol=TOLERANCIA)
    mesma_vertical = math.isclose(p1[0], p2[0], abs_tol=TOLERANCIA)
    if not (mesma_horizontal or mesma_vertical):
        raise ValueError(
            "Focos fora de uma reta horizontal ou vertical: a hipérbole é girada "
            "(notebook 14)."
        )
    if a <= 0:
        raise ValueError("O semieixo real a precisa ser positivo.")
    if 2 * a >= distancia_focal - TOLERANCIA:
        raise ValueError(
            f"A diferença 2a = {_formatar_numero(2 * a)} precisa ser MENOR que a "
            f"distância entre os focos, {_formatar_numero(distancia_focal)}: num "
            "triângulo PF1F2, a diferença de dois lados é sempre menor que o terceiro."
        )
    c = distancia_focal / 2
    b = math.sqrt(c**2 - a**2)
    centro = (p1 + p2) / 2
    eixo = "x" if mesma_horizontal else "y"
    return (float(centro[0]) + 0.0, float(centro[1]) + 0.0), float(a), b, eixo


def valor_na_hiperbole(p: Ponto, hiperbole: Hiperbole) -> float:
    """Calcula o lado esquerdo da equação reduzida da hipérbole no ponto P.

    Deduzida no notebook 12 (Hipérbole).

    Com o eixo real horizontal: (x_P − x0)²/a² − (y_P − y0)²/b²; com o eixo real
    vertical: (y_P − y0)²/a² − (x_P − x0)²/b².

    Parâmetros:
        p: o ponto P, como (x, y).
        hiperbole: a tupla (centro, a, b, eixo).

    Retorna:
        O valor: menor que 1 entre os ramos, 1 sobre a hipérbole e maior que 1 na
        região de um dos focos.

    Exemplo:
        >>> valor_na_hiperbole((5, 0), ((0, 0), 4, 3, "x"))
        1.5625
    """
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    x, y = _como_ponto_2d(p)
    dx, dy = x - centro[0], y - centro[1]
    if eixo == "x":
        return float(dx**2 / a**2 - dy**2 / b**2)
    return float(dy**2 / a**2 - dx**2 / b**2)


def posicao_ponto_hiperbole(
    p: Ponto, hiperbole: Hiperbole, tolerancia: float = TOLERANCIA
) -> str:
    """Diz se o ponto P está sobre a hipérbole, na região de um foco ou entre os ramos.

    Deduzida no notebook 12 (Hipérbole).

    Compara o lado esquerdo da equação reduzida (`valor_na_hiperbole`) com 1: maior
    que 1 é a região "de dentro" de um ramo, a que contém um foco; menor que 1 é a
    região entre os dois ramos, a que contém o centro.

    Parâmetros:
        p: o ponto P, como (x, y).
        hiperbole: a tupla (centro, a, b, eixo).
        tolerancia: a tolerância para considerar o valor igual a 1.

    Retorna:
        Exatamente um destes textos: "sobre", "regiao dos focos" ou "entre os ramos".

    Exemplo:
        >>> posicao_ponto_hiperbole((0, 0), ((0, 0), 4, 3, "x"))
        'entre os ramos'
    """
    valor = valor_na_hiperbole(p, hiperbole)
    if math.isclose(valor, 1, rel_tol=tolerancia, abs_tol=tolerancia):
        return "sobre"
    return "regiao dos focos" if valor > 1 else "entre os ramos"


def tangente_a_hiperbole(p: Ponto, hiperbole: Hiperbole) -> tuple[float, float, float]:
    """Encontra a reta tangente à hipérbole no ponto P (que está nela).

    Deduzida no notebook 12 (Hipérbole).

    Como na elipse, troca-se (x − x0)² por (x_P − x0)(x − x0) e (y − y0)² por
    (y_P − y0)(y − y0): com o centro na origem e o eixo real horizontal,
    x_P·x/a² − y_P·y/b² = 1.

    Parâmetros:
        p: o ponto de tangência P, como (x, y), sobre a hipérbole.
        hiperbole: a tupla (centro, a, b, eixo).

    Retorna:
        A tupla (a, b, c) da tangente (cuidado: estes a, b, c são os coeficientes da
        reta, não os da hipérbole).

    Levanta:
        ValueError: se P não estiver sobre a hipérbole.

    Exemplo:
        >>> tangente_a_hiperbole((5, 2.25), ((0, 0), 4, 3, "x"))   # 5x − 4y − 16 = 0
        (0.3125, -0.25, -1.0)
    """
    if posicao_ponto_hiperbole(p, hiperbole, tolerancia=1e-7) != "sobre":
        raise ValueError(
            f"O ponto {_formatar_ponto('P', p)} não está sobre a hipérbole: só existe "
            "tangente NUM ponto da hipérbole."
        )
    centro, a, b, eixo = _como_hiperbole(hiperbole)
    x, y = _como_ponto_2d(p)
    x0, y0 = centro
    if eixo == "x":
        coef_x, coef_y = (x - x0) / a**2, -(y - y0) / b**2
    else:
        coef_x, coef_y = -(x - x0) / b**2, (y - y0) / a**2
    # coef_x·(x − x0) + coef_y·(y − y0) − 1 = 0, com os parênteses desenvolvidos
    termo = -coef_x * x0 - coef_y * y0 - 1
    return (round(float(coef_x), 12) + 0.0, round(float(coef_y), 12) + 0.0,
            round(float(termo), 12) + 0.0)


# --- Parábola (notebook 13) ---
# A parábola (vertice, p, abertura) tem o foco sobre o eixo, a p/2 do vértice, do lado
# da abertura, e a diretriz a p/2 do vértice, do outro lado. A equação reduzida é
# (x − x0)² = 2p(y − y0) quando ela abre para cima (com −2p para baixo, e com x e y
# trocados de papel nas deitadas). Todo ponto P dela tem PF = PD (excentricidade 1).
def _sentido_e_deitada(abertura: str) -> tuple[int, bool]:
    """Devolve (sentido, deitada): sentido +1 para "cima"/"direita" e −1 para
    "baixo"/"esquerda"; deitada é True para "direita"/"esquerda"."""
    return (1 if abertura in ("cima", "direita") else -1,
            abertura in ("direita", "esquerda"))


def elementos_da_parabola(parabola: Parabola) -> dict:
    """Calcula os elementos da parábola: vértice, parâmetro, foco, diretriz e eixo.

    Deduzida no notebook 13 (Parábola).

    O foco fica sobre o eixo, a p/2 do vértice, do lado para onde a parábola abre; a
    diretriz é perpendicular ao eixo, a p/2 do vértice, do outro lado. Com o vértice
    (x0, y0) e abertura para cima: foco (x0, y0 + p/2), diretriz y = y0 − p/2 e eixo
    x = x0.

    Parâmetros:
        parabola: a tupla (vertice, p, abertura).

    Retorna:
        Um dicionário com as chaves "vertice" e "foco" (tuplas (x, y)), "p",
        "abertura", "diretriz" e "eixo" (retas (a, b, c)) e "e" (sempre 1).

    Levanta:
        ValueError: se p não for positivo ou se a abertura não for válida.

    Exemplo:
        >>> elementos_da_parabola(((0, 0), 4, "cima"))["foco"]
        (0.0, 2.0)
    """
    vertice, p, abertura = _como_parabola(parabola)
    x0, y0 = float(vertice[0]), float(vertice[1])
    sentido, deitada = _sentido_e_deitada(abertura)
    if deitada:
        foco = (x0 + sentido * p / 2 + 0.0, y0 + 0.0)
        diretriz = (1.0, 0.0, -(x0 - sentido * p / 2) + 0.0)   # x = x0 ∓ p/2
        eixo = (0.0, 1.0, -y0 + 0.0)                          # y = y0
    else:
        foco = (x0 + 0.0, y0 + sentido * p / 2 + 0.0)
        diretriz = (0.0, 1.0, -(y0 - sentido * p / 2) + 0.0)   # y = y0 ∓ p/2
        eixo = (1.0, 0.0, -x0 + 0.0)                          # x = x0
    return {
        "vertice": (x0 + 0.0, y0 + 0.0),
        "p": p,
        "abertura": abertura,
        "foco": foco,
        "diretriz": diretriz,
        "eixo": eixo,
        "e": 1.0,
    }


def parabola_por_foco_e_diretriz(foco: Ponto, diretriz: Reta) -> tuple:
    """Encontra a parábola de foco F e diretriz d dados.

    Deduzida no notebook 13 (Parábola).

    O parâmetro p é a distância do foco à diretriz, o vértice é o ponto médio entre o
    foco e o pé da perpendicular do foco sobre a diretriz, e a parábola abre para o
    lado do foco.

    Parâmetros:
        foco: o foco F, como (x, y).
        diretriz: a reta (a, b, c) da diretriz, horizontal (a = 0) ou vertical (b = 0).

    Retorna:
        A tupla (vertice, p, abertura) da parábola.

    Levanta:
        ValueError: se a diretriz não for horizontal nem vertical (a parábola seria
            girada, assunto do notebook 14), ou se o foco estiver sobre a diretriz.

    Exemplo:
        >>> parabola_por_foco_e_diretriz((2, 3), (0, 1, 1))   # diretriz y = −1
        ((2.0, 1.0), 4.0, 'cima')
    """
    fx, fy = _como_ponto_2d(foco)
    a, b, c = _como_reta(diretriz)
    if abs(a) < TOLERANCIA:
        # Diretriz horizontal, y = k: a parábola abre para cima ou para baixo.
        k = -c / b
        if math.isclose(fy, k, abs_tol=TOLERANCIA):
            raise ValueError("O foco está sobre a diretriz: não existe parábola assim.")
        p = float(abs(fy - k))
        vertice = (float(fx) + 0.0, float(fy + k) / 2 + 0.0)
        abertura = "cima" if fy > k else "baixo"
    elif abs(b) < TOLERANCIA:
        # Diretriz vertical, x = k: a parábola abre para a direita ou para a esquerda.
        k = -c / a
        if math.isclose(fx, k, abs_tol=TOLERANCIA):
            raise ValueError("O foco está sobre a diretriz: não existe parábola assim.")
        p = float(abs(fx - k))
        vertice = (float(fx + k) / 2 + 0.0, float(fy) + 0.0)
        abertura = "direita" if fx > k else "esquerda"
    else:
        raise ValueError(
            "Diretriz inclinada (nem horizontal nem vertical): a parábola é girada "
            "(notebook 14)."
        )
    return vertice, float(p), abertura


def parabola_da_funcao_quadratica(a: float, b: float, c: float) -> tuple:
    """Encontra a parábola que é o gráfico de y = ax² + bx + c.

    Deduzida no notebook 13 (Parábola).

    O vértice vem das fórmulas do módulo 01, x_v = −b/(2a) e y_v = f(x_v); pela forma
    canônica, (x − x_v)² = (1/a)(y − y_v), então 2p = 1/|a|. A parábola abre para cima
    se a > 0 e para baixo se a < 0.

    Parâmetros:
        a, b, c: os coeficientes da função quadrática (cuidado: estes a, b, c são os da
            função, não os de uma reta).

    Retorna:
        A tupla (vertice, p, abertura) da parábola.

    Levanta:
        ValueError: se a = 0 (o gráfico é uma reta).

    Exemplo:
        >>> parabola_da_funcao_quadratica(1, -4, 7)
        ((2.0, 3.0), 0.5, 'cima')
    """
    if abs(a) < TOLERANCIA:
        raise ValueError("Com a = 0 o gráfico é uma reta, não uma parábola.")
    x_v = -b / (2 * a)
    y_v = a * x_v**2 + b * x_v + c
    p = 1 / (2 * abs(a))
    return (x_v + 0.0, y_v + 0.0), p, "cima" if a > 0 else "baixo"


def posicao_ponto_parabola(
    p: Ponto, parabola: Parabola, tolerancia: float = TOLERANCIA
) -> str:
    """Diz se o ponto P é interior, está sobre ou é exterior à parábola.

    Deduzida no notebook 13 (Parábola).

    Compara a distância ao foco, PF, com a distância à diretriz, PD: o lado "de
    dentro" é o do foco (PF < PD); o "de fora", o da diretriz (PF > PD).

    Parâmetros:
        p: o ponto P, como (x, y).
        parabola: a tupla (vertice, p, abertura).
        tolerancia: a tolerância para considerar PF igual a PD.

    Retorna:
        Exatamente um destes textos: "interior", "sobre" ou "exterior".

    Exemplo:
        >>> posicao_ponto_parabola((4, 2), ((0, 0), 4, "cima"))
        'sobre'
    """
    elementos = elementos_da_parabola(parabola)
    pf = distancia(p, elementos["foco"])
    pd = distancia_ponto_reta(p, elementos["diretriz"])
    if math.isclose(pf, pd, rel_tol=tolerancia, abs_tol=tolerancia):
        return "sobre"
    return "interior" if pf < pd else "exterior"


def tangente_a_parabola(p: Ponto, parabola: Parabola) -> tuple[float, float, float]:
    """Encontra a reta tangente à parábola no ponto P (que está nela).

    Deduzida no notebook 13 (Parábola).

    Na equação reduzida, troca-se o quadrado (x − x0)² por (x_P − x0)(x − x0) e o
    termo do 1º grau 2(y − y0) por (y − y0) + (y_P − y0). Com o vértice na origem e
    abertura para cima: x_P·x = p(y + y_P).

    Parâmetros:
        p: o ponto de tangência P, como (x, y), sobre a parábola.
        parabola: a tupla (vertice, p, abertura).

    Retorna:
        A tupla (a, b, c) da tangente.

    Levanta:
        ValueError: se P não estiver sobre a parábola.

    Exemplo:
        >>> tangente_a_parabola((4, 2), ((0, 0), 4, "cima"))   # x − y − 2 = 0
        (4.0, -4.0, -8.0)
    """
    if posicao_ponto_parabola(p, parabola, tolerancia=1e-7) != "sobre":
        raise ValueError(
            f"O ponto {_formatar_ponto('P', p)} não está sobre a parábola: só existe "
            "tangente NUM ponto da parábola."
        )
    vertice, parametro, abertura = _como_parabola(parabola)
    x, y = _como_ponto_2d(p)
    x0, y0 = vertice
    sentido, deitada = _sentido_e_deitada(abertura)
    if deitada:
        # (y_P − y0)(y − y0) − sentido·p·[(x − x0) + (x_P − x0)] = 0
        coef_x, coef_y = -sentido * parametro, y - y0
        termo = -coef_y * y0 + sentido * parametro * x0 - sentido * parametro * (x - x0)
    else:
        # (x_P − x0)(x − x0) − sentido·p·[(y − y0) + (y_P − y0)] = 0
        coef_x, coef_y = x - x0, -sentido * parametro
        termo = -coef_x * x0 + sentido * parametro * y0 - sentido * parametro * (y - y0)
    return (round(float(coef_x), 12) + 0.0, round(float(coef_y), 12) + 0.0,
            round(float(termo), 12) + 0.0)


# --- Translação, rotação e cônica geral (notebook 14) ---
# Mudar os eixos não é mover a figura: a curva fica parada e só as coordenadas mudam.
# Com a nova origem O'(h, k) e os eixos girados de θ (do eixo x para o eixo x', no
# sentido anti-horário), um ponto tem coordenadas (x', y') no sistema novo, com
#     x = h + x'·cos θ − y'·sen θ    e    y = k + x'·sen θ + y'·cos θ.
# Para reescrever uma equação no sistema novo, substitui-se x e y por essas expressões.
# Os ângulos são dados em GRAUS, como em todo o módulo.
def _limpar(valor: float, escala: float) -> float:
    """Troca por 0.0 um número que só não é zero por causa dos arredondamentos.

    "Muito pequeno" é comparado com a `escala` (o maior coeficiente da equação): assim
    a mesma regra serve para equações com números grandes ou pequenos.
    """
    return 0.0 if abs(valor) < 1e-12 * max(escala, 1.0) else float(valor) + 0.0


def para_eixos_novos(
    p: Ponto, origem: Ponto = (0, 0), angulo: float = 0
) -> tuple[float, float]:
    """Calcula as coordenadas (x', y') de um ponto no sistema transladado e girado.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    Primeiro a translação (o deslocamento de O' até P), depois a projeção nos versores
    dos eixos novos: x' = (x − h)·cos θ + (y − k)·sen θ e
    y' = −(x − h)·sen θ + (y − k)·cos θ.

    Parâmetros:
        p: o ponto P, como (x, y), no sistema original.
        origem: a nova origem O'(h, k).
        angulo: o ângulo θ do eixo x para o eixo x', em graus.

    Retorna:
        A tupla (x', y').

    Exemplo:
        >>> para_eixos_novos((2, 1), (2, 1), 30)
        (0.0, 0.0)
    """
    x, y = _como_ponto_2d(p)
    h, k = _como_ponto_2d(origem)
    t = math.radians(angulo)   # o math trabalha em radianos
    dx, dy = x - h, y - k
    return (float(dx * math.cos(t) + dy * math.sin(t)) + 0.0,
            float(-dx * math.sin(t) + dy * math.cos(t)) + 0.0)


def para_eixos_originais(
    p_linha: Ponto, origem: Ponto = (0, 0), angulo: float = 0
) -> tuple[float, float]:
    """Calcula as coordenadas (x, y) no sistema original de um ponto dado no sistema novo.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    É o caminho de volta de `para_eixos_novos`: x = h + x'·cos θ − y'·sen θ e
    y = k + x'·sen θ + y'·cos θ.

    Parâmetros:
        p_linha: o ponto, como (x', y'), no sistema novo.
        origem: a nova origem O'(h, k), nas coordenadas originais.
        angulo: o ângulo θ do eixo x para o eixo x', em graus.

    Retorna:
        A tupla (x, y).

    Exemplo:
        >>> para_eixos_originais((2, 0), (0, 0), 90)   # sobre o eixo y'
        (0.0, 2.0)
    """
    x_linha, y_linha = _como_ponto_2d(p_linha)
    h, k = _como_ponto_2d(origem)
    t = math.radians(angulo)   # o math trabalha em radianos
    x = h + x_linha * math.cos(t) - y_linha * math.sin(t)
    y = k + x_linha * math.sin(t) + y_linha * math.cos(t)
    return round(float(x), 12) + 0.0, round(float(y), 12) + 0.0


def transladar_equacao(coefs: Conica, h: float, k: float) -> tuple[float, ...]:
    """Reescreve a equação no sistema de eixos com a origem levada para (h, k).

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    Substituindo x = x' + h e y = y' + k, os termos do 2º grau não mudam e
    D' = 2Ah + Bk + D, E' = Bh + 2Ck + E, F' = (o lado esquerdo calculado em (h, k)).

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).
        h, k: as coordenadas da nova origem O'.

    Retorna:
        A tupla (A', B', C', D', E', F') no sistema novo.

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> transladar_equacao((9, 0, 25, -36, 50, -164), 2, -1)
        (9.0, 0.0, 25.0, 0.0, 0.0, -225.0)
    """
    A, B, C, D, E, F = _como_conica(coefs)
    escala = max(abs(numero) for numero in (A, B, C, D, E, F))
    novo_D = 2 * A * h + B * k + D
    novo_E = B * h + 2 * C * k + E
    novo_F = A * h**2 + B * h * k + C * k**2 + D * h + E * k + F
    return tuple(_limpar(valor, escala) for valor in (A, B, C, novo_D, novo_E, novo_F))


def rotacionar_equacao(coefs: Conica, angulo: float) -> tuple[float, ...]:
    """Reescreve a equação no sistema de eixos girado de `angulo` (em graus).

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    Substituindo x = x'·cos θ − y'·sen θ e y = x'·sen θ + y'·cos θ:
        A' = A·cos²θ + B·cos θ·sen θ + C·sen²θ
        B' = 2(C − A)·sen θ·cos θ + B(cos²θ − sen²θ)
        C' = A·sen²θ − B·sen θ·cos θ + C·cos²θ
        D' = D·cos θ + E·sen θ,   E' = −D·sen θ + E·cos θ,   F' = F.

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).
        angulo: o ângulo θ do eixo x para o eixo x', em graus.

    Retorna:
        A tupla (A', B', C', D', E', F') no sistema girado.

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> rotacionar_equacao((5, -6, 5, 0, 0, -8), 45)
        (2.0, 0.0, 8.0, 0.0, 0.0, -8.0)
    """
    A, B, C, D, E, F = _como_conica(coefs)
    escala = max(abs(numero) for numero in (A, B, C, D, E, F))
    t = math.radians(angulo)   # o math trabalha em radianos
    c, s = math.cos(t), math.sin(t)
    novos = (
        A * c**2 + B * c * s + C * s**2,
        2 * (C - A) * s * c + B * (c**2 - s**2),
        A * s**2 - B * s * c + C * c**2,
        D * c + E * s,
        -D * s + E * c,
        F,
    )
    # Arredondamos em 14 algarismos significativos (contados a partir do maior
    # coeficiente) para que 2 apareça como 2.0, e não como 1.9999999999999996.
    casas = 14 - max(0, int(math.log10(max(escala, 1.0))))
    return tuple(_limpar(round(valor, casas), escala) for valor in novos)


def angulo_que_elimina_xy(coefs: Conica) -> float:
    """Calcula o ângulo de rotação dos eixos que faz o termo xy desaparecer.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    É o θ entre 0° e 90° (exclusive) com cotg 2θ = (A − C)/B. Se B = 0, não é preciso
    girar (θ = 0); se A = C e B ≠ 0, θ = 45°.

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).

    Retorna:
        O ângulo θ, em graus.

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> round(angulo_que_elimina_xy((369, -384, 481, -1092, -194, -4436)), 2)
        36.87
    """
    A, B, C, D, E, F = _como_conica(coefs)
    escala = max(abs(numero) for numero in (A, B, C, D, E, F))
    if abs(B) < 1e-12 * max(escala, 1.0):
        return 0.0
    # tg 2θ = B/(A − C). O atan2 acerta o quadrante de 2θ; o "% 180" escolhe o 2θ
    # entre 0° e 180° (a cotangente se repete de 180° em 180°), ou seja, θ entre 0° e 90°.
    dois_theta = math.degrees(math.atan2(B, A - C)) % 180
    return dois_theta / 2


def discriminante_conica(coefs: Conica) -> float:
    """Calcula o discriminante B² − 4AC da equação do 2º grau.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    Ele não muda quando os eixos giram, e o sinal dá o tipo: negativo, tipo elipse;
    zero, tipo parábola; positivo, tipo hipérbole.

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).

    Retorna:
        O número B² − 4AC.

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> discriminante_conica((369, -384, 481, -1092, -194, -4436))
        -562500.0
    """
    A, B, C, _, _, _ = _como_conica(coefs)
    return B**2 - 4 * A * C


def reduzir_conica(coefs: Conica, tolerancia: float = 1e-9) -> dict:
    """Reduz a equação do 2º grau: gira, translada, classifica e lê a forma reduzida.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    O procedimento: (1) girar os eixos do ângulo que elimina o termo xy; (2) completar
    quadrados, isto é, transladar a origem para o centro (ou para o vértice); (3) ler o
    tipo pelos sinais dos coeficientes que sobraram.

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).
        tolerancia: abaixo de `tolerancia` vezes o maior coeficiente, um número é
            considerado zero.

    Retorna:
        Um dicionário com as chaves:
        - "tipo": o mesmo texto de `classificar_conica`;
        - "angulo": o ângulo θ da rotação usada, em graus;
        - "origem": a nova origem O' (o centro, o vértice ou, nas degeneradas, um
          ponto do eixo de simetria), nas coordenadas ORIGINAIS;
        - "coeficientes_reduzidos": a tupla (A, B, C, D, E, F) no sistema novo
          (girado e transladado);
        - "forma" (só nas cônicas não degeneradas): a tupla da cônica NO SISTEMA NOVO,
          no formato dos notebooks 08 (circunferência), 11 (elipse), 12 (hipérbole) ou
          13 (parábola). O centro (ou vértice) dela é sempre (0, 0).

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> r = reduzir_conica((369, -384, 481, -1092, -194, -4436))
        >>> r["tipo"], r["origem"], r["forma"]
        ('elipse', (2.0, 1.0), ((0.0, 0.0), 5.0, 3.0, 'x'))
    """
    numeros = _como_conica(coefs)
    escala = max(abs(numero) for numero in numeros)

    def eh_zero(valor: float) -> bool:
        return abs(valor) < tolerancia * escala

    # 1) Girar: o termo xy some.
    theta = angulo_que_elimina_xy(numeros)
    A1, _, C1, D1, E1, F1 = rotacionar_equacao(numeros, theta)
    zero_a, zero_c = eh_zero(A1), eh_zero(C1)
    forma = None
    if not zero_a and not zero_c:
        # 2) Completar quadrados nas duas variáveis: A1(x' − h)² + C1(y' − k)² = K.
        h, k = -D1 / (2 * A1), -E1 / (2 * C1)
        K = A1 * h**2 + C1 * k**2 - F1
        reduzidos = (A1, 0.0, C1, 0.0, 0.0, -K)
        if A1 * C1 > 0:
            if eh_zero(K):
                tipo = "ponto"
            elif K * A1 < 0:
                tipo = "vazio"
            elif math.isclose(A1, C1, rel_tol=1e-9):
                tipo = "circunferencia"
                forma = ((0.0, 0.0), math.sqrt(K / A1))
            else:
                tipo = "elipse"
                horizontal, vertical = math.sqrt(K / A1), math.sqrt(K / C1)
                eixo = "x" if horizontal >= vertical else "y"
                forma = ((0.0, 0.0), max(horizontal, vertical),
                         min(horizontal, vertical), eixo)
        elif eh_zero(K):
            tipo = "par de retas concorrentes"
        else:
            tipo = "hiperbole"
            if K / A1 > 0:   # o termo positivo é o do x': eixo real horizontal
                forma = ((0.0, 0.0), math.sqrt(K / A1), math.sqrt(-K / C1), "x")
            else:
                forma = ((0.0, 0.0), math.sqrt(K / C1), math.sqrt(-K / A1), "y")
    else:
        # Tipo parábola: só uma das variáveis aparece ao quadrado. Para não escrever
        # tudo duas vezes, chamamos de "u" a variável ao quadrado e de "w" a outra.
        deitada = zero_a                  # x' não aparece ao quadrado: parábola deitada
        Q, Du, Dw = (C1, E1, D1) if deitada else (A1, D1, E1)
        centro_u = -Du / (2 * Q)
        resto = F1 - Q * centro_u**2      # Q(u − centro_u)² + Dw·w + resto = 0
        if not eh_zero(Dw):
            centro_w = -resto / Dw        # Q(u − centro_u)² = −Dw(w − centro_w)
            coeficiente = -Dw / Q         # (u − centro_u)² = coeficiente·(w − centro_w)
            tipo = "parabola"
            if deitada:
                abertura = "direita" if coeficiente > 0 else "esquerda"
            else:
                abertura = "cima" if coeficiente > 0 else "baixo"
            forma = ((0.0, 0.0), abs(coeficiente) / 2, abertura)
            reduzidos = (0.0, 0.0, Q, Dw, 0.0, 0.0) if deitada else (
                Q, 0.0, 0.0, 0.0, Dw, 0.0)
        else:
            centro_w = 0.0
            K = -resto / Q                # (u − centro_u)² = K
            if eh_zero(K):
                tipo = "reta dupla"
            elif K > 0:
                tipo = "par de retas paralelas"
            else:
                tipo = "vazio"
            reduzidos = (0.0, 0.0, Q, 0.0, 0.0, resto) if deitada else (
                Q, 0.0, 0.0, 0.0, 0.0, resto)
        h, k = (centro_w, centro_u) if deitada else (centro_u, centro_w)
    # 3) A nova origem, de volta ao sistema original (desfazendo a rotação).
    origem = para_eixos_originais((h, k), (0, 0), theta)
    resultado = {
        "tipo": tipo,
        "angulo": theta,
        "origem": origem,
        "coeficientes_reduzidos": tuple(_limpar(v, escala) for v in reduzidos),
    }
    if forma is not None:
        resultado["forma"] = forma
    return resultado


def classificar_conica(coefs: Conica, tolerancia: float = 1e-9) -> str:
    """Diz que curva a equação Ax² + Bxy + Cy² + Dx + Ey + F = 0 representa.

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    O discriminante B² − 4AC dá a família (tipo elipse, tipo parábola ou tipo
    hipérbole); a forma reduzida (veja `reduzir_conica`) decide entre a cônica de
    verdade e as degeneradas.

    Parâmetros:
        coefs: a tupla (A, B, C, D, E, F).
        tolerancia: abaixo de `tolerancia` vezes o maior coeficiente, um número é
            considerado zero.

    Retorna:
        Exatamente um destes textos (sem acentos): "circunferencia", "elipse",
        "hiperbole", "parabola", "ponto", "vazio", "par de retas concorrentes",
        "par de retas paralelas" ou "reta dupla".

    Levanta:
        ValueError: se A = B = C = 0.

    Exemplo:
        >>> classificar_conica((0, 1, 0, 0, 0, -1))
        'hiperbole'
        >>> classificar_conica((1, 0, -1, -2, 0, 1))
        'par de retas concorrentes'
    """
    return reduzir_conica(coefs, tolerancia)["tipo"]


def conica_por_foco_diretriz(foco: Ponto, diretriz: Reta, e: float) -> tuple[float, ...]:
    """Encontra a equação dos pontos P com PF = e·d(P, diretriz).

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    Elevando ao quadrado, PF² = e²·(ax + by + c)²/(a² + b²); multiplicando tudo por
    a² + b², a equação fica sem frações. Vale para qualquer posição da diretriz: uma
    diretriz inclinada dá uma cônica girada (com termo xy). Com e < 1 sai uma elipse;
    com e = 1, uma parábola; com e > 1, uma hipérbole. Se o foco estiver sobre a
    diretriz, a equação é de uma cônica degenerada.

    Parâmetros:
        foco: o foco F, como (x, y).
        diretriz: a reta (a, b, c) da diretriz.
        e: a excentricidade (positiva).

    Retorna:
        A tupla (A, B, C, D, E, F) da cônica.

    Levanta:
        ValueError: se e não for positivo ou se a diretriz não for uma reta válida.

    Exemplo:
        >>> conica_por_foco_diretriz((0, 0), (1, 0, 4), 0.5)   # 3x² + 4y² − 8x − 16 = 0
        (0.75, 0.0, 1.0, -2.0, 0.0, -4.0)
    """
    if e <= 0:
        raise ValueError(
            "A excentricidade e precisa ser positiva (a circunferência, com e = 0, não "
            "tem diretriz)."
        )
    fx, fy = _como_ponto_2d(foco)
    a, b, c = _como_reta(diretriz)
    n2 = a**2 + b**2   # o quadrado do módulo do vetor normal da diretriz
    e2 = e**2
    novos = (
        n2 - e2 * a**2,
        -2 * e2 * a * b,
        n2 - e2 * b**2,
        -2 * fx * n2 - 2 * e2 * a * c,
        -2 * fy * n2 - 2 * e2 * b * c,
        (fx**2 + fy**2) * n2 - e2 * c**2,
    )
    escala = max(abs(numero) for numero in novos)
    return tuple(_limpar(round(valor, 12), escala) for valor in novos)


def coeficientes_da_conica(forma: tuple, tipo: str | None = None) -> tuple[float, ...]:
    """Escreve uma circunferência, elipse, hipérbole ou parábola na forma (A, ..., F).

    Deduzida no notebook 14 (Translação, rotação e cônica geral).

    É o caminho inverso da redução: parte da tupla de uma cônica de eixos paralelos
    aos eixos coordenados e desenvolve os quadrados da equação reduzida.

    O tipo é reconhecido pelo formato da tupla: (centro, raio) é uma circunferência e
    (vertice, p, abertura) é uma parábola. A elipse e a hipérbole têm o MESMO formato,
    (centro, a, b, eixo): uma tupla de quatro partes é lida como elipse, a menos que
    você informe tipo="hiperbole".

    Parâmetros:
        forma: a tupla da cônica (notebooks 08, 11, 12 e 13).
        tipo: "elipse" ou "hiperbole", só para tuplas de quatro partes (opcional).

    Retorna:
        A tupla (A, B, C, D, E, F), sem nenhuma simplificação.

    Levanta:
        ValueError: se a tupla não tiver 2, 3 ou 4 partes, se alguma parte for
            inválida, ou se o tipo não for "elipse" nem "hiperbole".

    Exemplo:
        >>> coeficientes_da_conica(((2, -1), 5, 3, "x"))
        (9.0, 0.0, 25.0, -36.0, 50.0, -164.0)
        >>> coeficientes_da_conica(((0, 0), 4, 3, "x"), tipo="hiperbole")
        (9.0, 0.0, -16.0, 0.0, 0.0, -144.0)
    """
    try:
        partes = len(forma)
    except TypeError:
        partes = 0
    if partes == 2:
        centro, raio = forma
        if raio <= 0:
            raise ValueError("O raio de uma circunferência precisa ser positivo.")
        x0, y0 = _como_ponto_2d(centro)
        # (x − x0)² + (y − y0)² − r² = 0
        P, Q, R = 1.0, 1.0, -float(raio) ** 2
    elif partes == 3:
        vertice, p, abertura = _como_parabola(forma)
        x0, y0 = vertice
        sentido, deitada = _sentido_e_deitada(abertura)
        if deitada:
            # (y − y0)² − sentido·2p(x − x0) = 0
            coeficientes = (0.0, 0.0, 1.0, -sentido * 2 * p, -2 * y0,
                            y0**2 + sentido * 2 * p * x0)
        else:
            # (x − x0)² − sentido·2p(y − y0) = 0
            coeficientes = (1.0, 0.0, 0.0, -2 * x0, -sentido * 2 * p,
                            x0**2 + sentido * 2 * p * y0)
        return tuple(float(v) + 0.0 for v in coeficientes)
    elif partes == 4:
        tipo_sem_acento = (tipo or "elipse").strip().lower().replace("é", "e")
        if tipo_sem_acento == "elipse":
            centro, _, _, _ = _como_elipse(forma)
            horizontal, vertical = _semieixos_na_horizontal_e_na_vertical(forma)
            # (x − x0)²/h² + (y − y0)²/v² = 1, multiplicada por h²·v²
            P, Q, R = vertical**2, horizontal**2, -(horizontal**2) * vertical**2
        elif tipo_sem_acento == "hiperbole":
            centro, a, b, eixo = _como_hiperbole(forma)
            if eixo == "x":   # (x − x0)²/a² − (y − y0)²/b² = 1, vezes a²·b²
                P, Q = b**2, -(a**2)
            else:             # (y − y0)²/a² − (x − x0)²/b² = 1, vezes a²·b²
                P, Q = -(a**2), b**2
            R = -(a**2) * b**2
        else:
            raise ValueError(
                f'O tipo de uma tupla (centro, a, b, eixo) precisa ser "elipse" ou '
                f'"hiperbole", mas recebi {tipo!r}.'
            )
        x0, y0 = centro
    else:
        raise ValueError(
            "Esperava a tupla de uma circunferência (centro, raio), de uma parábola "
            "(vertice, p, abertura) ou de uma elipse ou hipérbole (centro, a, b, eixo), "
            f"mas recebi {forma!r}."
        )
    # P(x − x0)² + Q(y − y0)² + R = 0, desenvolvida.
    coeficientes = (P, 0.0, Q, -2 * P * x0, -2 * Q * y0, P * x0**2 + Q * y0**2 + R)
    return tuple(float(v) + 0.0 for v in coeficientes)
