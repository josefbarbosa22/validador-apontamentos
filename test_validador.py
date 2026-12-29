from datetime import date, timedelta

from validador import validar

HOJE = date(2026, 12, 28)
ONTEM = HOJE - timedelta(days=1)
AMANHA = HOJE + timedelta(days=1)


def test_aceito_um_antes_do_limite():
    assert validar(ONTEM, 76, 100, HOJE)[0] == "aceito"


def test_alerta_no_limite_inferior():
    assert validar(ONTEM, 75, 100, HOJE)[0] == "alerta"


def test_alerta_no_limite_superior():
    assert validar(ONTEM, 125, 100, HOJE)[0] == "alerta"


def test_producao_negativa():
    assert validar(ONTEM, -5, 100, HOJE)[0] == "rejeitado"


def test_data_futura():
    assert validar(AMANHA, 90, 100, HOJE)[0] == "rejeitado"


def test_hoje_nao_e_futuro():
    assert validar(HOJE, 100, 100, HOJE)[0] == "aceito"


def test_mostra_os_dois_motivos():
    motivo = validar(AMANHA, -92, 70, HOJE)[1]
    assert motivo == "data futura; produção negativa"


def test_meta_zero_com_producao():
    assert validar(ONTEM, 10, 0, HOJE)[0] == "alerta"


def test_meta_zero_sem_producao():
    assert validar(ONTEM, 0, 0, HOJE)[0] == "aceito"