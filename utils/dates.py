from datetime import date, timedelta

def get_week_range(data: date) -> tuple[date, date]:
    """
    Devolve o intervalo da semana (segunda a domingo) da data fornecida.
    """
    weekday = data.weekday()  # Segunda-feira é 0, domingo é 6
    start = data - timedelta(days=weekday)
    end = start + timedelta(days=6)
    return start, end

def get_month_range(data: date) -> tuple[date, date]:
    """
    Devolve o primeiro e o último dia do mês da data fornecida.
    """
    primeiro_dia = data.replace(day=1)
    if data.month == 12:
        proximo_mes = data.replace(year=data.year + 1, month=1, day=1)
    else:
        proximo_mes = data.replace(month=data.month + 1, day=1)
    ultimo_dia = proximo_mes - timedelta(days=1)
    return primeiro_dia, ultimo_dia
