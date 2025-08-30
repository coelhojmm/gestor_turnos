# utils/datas.py

from datetime import date, timedelta
import calendar
from typing import List

def datas_da_semana(referencia: date = None) -> List[date]:
    """
    Retorna uma lista com as datas (de segunda a domingo) da semana referente à data indicada.
    Se nenhuma data for fornecida, usa a data de hoje.
    """
    if referencia is None:
        referencia = date.today()
    inicio_semana = referencia - timedelta(days=referencia.weekday())
    return [inicio_semana + timedelta(days=i) for i in range(7)]

def datas_do_mes(ano: int, mes: int) -> List[date]:
    """
    Retorna todas as datas do mês especificado (ano, mês).
    """
    ultimo_dia = calendar.monthrange(ano, mes)[1]
    return [date(ano, mes, dia) for dia in range(1, ultimo_dia + 1)]

def eh_fim_de_semana(data: date) -> bool:
    """
    Verifica se uma data é sábado (5) ou domingo (6).
    """
    return data.weekday() >= 5

def formatar_data(d: date, formato: str = "%d-%m-%Y") -> str:
    """
    Retorna a data formatada como string, usando o formato especificado.
    """
    return d.strftime(formato)
