# config/config_turnos_essenciais.py
"""
Configuração dos turnos essenciais e função para verificar a sua atribuição.
Inclui lógica para considerar turnos alternativos como válidos.
"""

from collections import defaultdict

# Turnos essenciais por dia da semana com alternativas permitidas
turnos_essenciais = {
    "Segunda": ["M-Al"],
    "Terça": ["M-Al"],
    "Quarta": ["M-Al"],
    "Quinta": ["M-Al"],
    "Sexta": ["M-Al"],
    "Sábado": ["M-Al"],
}

# Alternativas aceites para cada turno essencial
alternativas_turno = {
    "M-Al": ["M-Al", "T-Al"]  # T-Al é considerado alternativa válida para M-Al
    # Podes adicionar mais se necessário, como:
    # "T-Hem": ["T-Hem", "M-Hem"]
}

def verificar_turnos_essenciais(eventos: list[dict], requisitos: dict[str, list[str]]) -> list[str]:
    """
    Verifica se os turnos essenciais (ou suas alternativas) estão atribuídos a pelo menos um colaborador por dia.

    eventos: lista de dicionários com campos "dia" e "sigla".
    requisitos: dicionário com dias da semana como chave e lista de turnos essenciais como valor.
    """
    faltas = []

    # Agrupar os turnos por dia
    turnos_por_dia = defaultdict(list)
    for evento in eventos:
        dia = evento.get("dia")
        sigla = evento.get("sigla", "").strip()
        if dia and sigla:
            turnos_por_dia[dia].append(sigla)

    # Verificar requisitos por dia
    for dia, essenciais in requisitos.items():
        turnos_no_dia = turnos_por_dia.get(dia, [])
        for turno in essenciais:
            alternativas = alternativas_turno.get(turno, [turno])
            if not any(t in turnos_no_dia for t in alternativas):
                faltas.append(f"Turno essencial '{turno}' não atribuído em {dia}.")

    return faltas
