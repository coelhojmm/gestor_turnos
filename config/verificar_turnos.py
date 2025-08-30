# config/config_turnos_essenciais.py

"""
Define os turnos essenciais por dia da semana.
Inclui a função para verificar se estão todos preenchidos.
"""

from typing import List, Dict

# Dicionário com os turnos essenciais por dia (podem ser múltiplos ou alternativos)
turnos_essenciais = {
    "Monday": [["M-Al", "T-Al"], "M-Hem", "T-Hem"],
    "Tuesday": [["M-Al", "T-Al"], "M-Hem", "T-Hem"],
    "Wednesday": [["M-Al", "T-Al"], "M-Hem", "T-Hem"],
    "Thursday": [["M-Al", "T-Al"], "M-Hem", "T-Hem"],
    "Friday": [["M-Al", "T-Al"], "M-Hem", "T-Hem"],
    "Saturday": ["M-Hem"],
    "Sunday": []  # Não há turnos ao domingo
}


def verificar_turnos_essenciais(eventos: List[Dict[str, str]], config_essenciais: Dict[str, List]) -> List[str]:
    """
    Verifica se todos os turnos essenciais estão atribuídos.
    Recebe eventos no formato [{"dia": "Monday", "sigla": "M-Al"}, ...]
    """
    dias_em_falta = []

    # Agrupar os turnos registados por dia
    eventos_por_dia = {}
    for evento in eventos:
        dia = evento["dia"]
        sigla = evento["sigla"]
        eventos_por_dia.setdefault(dia, []).append(sigla)

    # Verificação de essenciais
    for dia, lista_turnos in config_essenciais.items():
        turnos_atribuidos = eventos_por_dia.get(dia, [])
        for turno in lista_turnos:
            if isinstance(turno, list):
                # Pelo menos um dos turnos alternativos deve existir
                if not any(t in turnos_atribuidos for t in turno):
                    dias_em_falta.append(f"{dia}: {' ou '.join(turno)}")
            else:
                if turno not in turnos_atribuidos:
                    dias_em_falta.append(f"{dia}: {turno}")

    return dias_em_falta
