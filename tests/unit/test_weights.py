import copy

import pytest

from core.ahp import priorities_to_weights
from core.weights import (
    WeightError,
    WeightErrorKind,
    find_weight_errors,
    is_valid_weight,
    iter_groups,
)
from staticfiles import DEFAULT_PRE_CONFIG

MODIFIABILITY = "maintainability/modifiability/measures"


def _config():
    return copy.deepcopy(DEFAULT_PRE_CONFIG)


def _measure(config, key):
    for characteristic in config["characteristics"]:
        for subcharacteristic in characteristic["subcharacteristics"]:
            for measure in subcharacteristic["measures"]:
                if measure["key"] == key:
                    return measure
    raise KeyError(key)


def _flat_config(*weights):
    return {
        "characteristics": [
            {
                "key": f"c{i}",
                "weight": weight,
                "subcharacteristics": [
                    {
                        "key": f"s{i}",
                        "weight": 100,
                        "measures": [{"key": f"m{i}", "weight": 100}],
                    }
                ],
            }
            for i, weight in enumerate(weights)
        ]
    }


def test_configuracao_padrao_nao_tem_erros():
    assert find_weight_errors(_config()) == []


def test_pesos_decimais_que_somam_100_sao_aceitos():
    assert find_weight_errors(_flat_config(33.3, 33.3, 33.4)) == []


def test_grupo_de_uma_entidade_com_peso_100_e_valido():
    assert find_weight_errors(_flat_config(100)) == []


def test_nao_altera_a_configuracao_recebida():
    config = _config()
    original = copy.deepcopy(config)

    find_weight_errors(config)

    assert config == original


def test_caracteristicas_somando_90_apontam_o_grupo_e_o_total():
    config = _config()
    config["characteristics"][0]["weight"] -= 10

    assert find_weight_errors(config) == [
        WeightError("characteristics", WeightErrorKind.SUM, total=90)
    ]


def test_subcaracteristicas_usam_o_caminho_da_caracteristica():
    config = _config()
    first = config["characteristics"][0]
    first["subcharacteristics"][0]["weight"] += 1

    assert find_weight_errors(config) == [
        WeightError(
            f"{first['key']}/subcharacteristics", WeightErrorKind.SUM, total=101
        )
    ]


def test_medidas_usam_o_caminho_da_subcaracteristica():
    config = _config()
    _measure(config, "technical_debt_ratio")["weight"] = 30

    assert find_weight_errors(config) == [
        WeightError(MODIFIABILITY, WeightErrorKind.SUM, total=105)
    ]


def test_lista_todos_os_grupos_invalidos_na_ordem_do_arquivo():
    config = _config()
    first = config["characteristics"][0]
    first["weight"] += 7
    first["subcharacteristics"][0]["weight"] += 1
    _measure(config, "technical_debt_ratio")["weight"] = 30

    assert [error.group_path for error in find_weight_errors(config)] == [
        "characteristics",
        f"{first['key']}/subcharacteristics",
        MODIFIABILITY,
    ]


def test_pesos_decimais_que_nao_somam_100_sao_recusados():
    assert find_weight_errors(_flat_config(33.33, 33.33, 33.33)) == [
        WeightError("characteristics", WeightErrorKind.SUM, total=pytest.approx(99.99))
    ]


def test_grupo_de_uma_entidade_precisa_pesar_100():
    assert find_weight_errors(_flat_config(90)) == [
        WeightError("characteristics", WeightErrorKind.SUM, total=90)
    ]


@pytest.mark.parametrize("value", ["abc", -5, 120, True, float("nan"), float("inf")])
def test_peso_invalido_aponta_entidade_e_valor(value):
    config = _config()
    _measure(config, "commented_file_density")["weight"] = value

    errors = find_weight_errors(config)

    assert len(errors) == 1
    error = errors[0]
    assert (error.group_path, error.kind, error.entity) == (
        MODIFIABILITY,
        WeightErrorKind.INVALID_WEIGHT,
        "commented_file_density",
    )
    assert error.value is value


def test_peso_ausente_vem_como_none():
    config = _config()
    del _measure(config, "commented_file_density")["weight"]

    assert find_weight_errors(config) == [
        WeightError(
            MODIFIABILITY,
            WeightErrorKind.INVALID_WEIGHT,
            entity="commented_file_density",
            value=None,
        )
    ]


def test_grupo_com_peso_invalido_nao_tem_a_soma_conferida():
    config = _flat_config(10, 10)
    config["characteristics"][0]["weight"] = "abc"

    kinds = [error.kind for error in find_weight_errors(config)]

    assert kinds == [WeightErrorKind.INVALID_WEIGHT]


def test_aponta_cada_peso_invalido_do_grupo():
    config = _flat_config(None, "x", 100)

    assert [error.entity for error in find_weight_errors(config)] == ["c0", "c1"]


def test_subcaracteristica_sem_medidas_e_grupo_vazio():
    config = _flat_config(100)
    config["characteristics"][0]["subcharacteristics"][0]["measures"] = []

    assert find_weight_errors(config) == [
        WeightError("c0/s0/measures", WeightErrorKind.EMPTY_GROUP)
    ]


def test_caracteristica_sem_subcaracteristicas_e_grupo_vazio():
    config = _flat_config(100)
    config["characteristics"][0]["subcharacteristics"] = []

    assert find_weight_errors(config) == [
        WeightError("c0/subcharacteristics", WeightErrorKind.EMPTY_GROUP)
    ]


@pytest.mark.parametrize("config", [{}, {"characteristics": []}])
def test_configuracao_sem_caracteristicas_e_grupo_vazio(config):
    assert find_weight_errors(config) == [
        WeightError("characteristics", WeightErrorKind.EMPTY_GROUP)
    ]


@pytest.mark.parametrize(
    "group_path, level",
    [
        ("characteristics", "characteristics"),
        ("reliability/subcharacteristics", "subcharacteristics"),
        (MODIFIABILITY, "measures"),
    ],
)
def test_level_e_o_ultimo_trecho_do_caminho(group_path, level):
    assert WeightError(group_path, WeightErrorKind.SUM).level == level


@pytest.mark.parametrize("value", [0, 100, 50, 33.3])
def test_is_valid_weight_aceita_numeros_de_0_a_100(value):
    assert is_valid_weight(value)


@pytest.mark.parametrize(
    "value", [None, "50", -0.1, 100.1, True, False, float("nan"), float("inf")]
)
def test_is_valid_weight_recusa_o_resto(value):
    assert not is_valid_weight(value)


def test_iter_groups_percorre_em_pre_ordem_com_o_group_path():
    config = _flat_config(10, 90)

    assert [group_path for group_path, _ in iter_groups(config)] == [
        "characteristics",
        "c0/subcharacteristics",
        "c0/s0/measures",
        "c1/subcharacteristics",
        "c1/s1/measures",
    ]


def test_iter_groups_devolve_os_itens_do_proprio_config():
    config = _flat_config(100)

    _, items = next(iter_groups(config))

    assert items is config["characteristics"]


@pytest.mark.parametrize(
    "priorities",
    [
        {"A": 1.0},
        {"A": 0.5, "B": 0.5},
        {"A": 1 / 3, "B": 1 / 3, "C": 1 / 3},
        {"A": 0.87499999999, "B": 0.12500000001},
        {"A": 0.996, "B": 0.004},
        {key: 1 / 7 for key in "ABCDEFG"},
        {
            "passed_tests": 0.649118,
            "test_builds": 0.07192743,
            "test_coverage": 0.27895457,
        },
    ],
)
def test_pesos_gerados_pelo_ahp_passam_na_validacao(priorities):
    weights = priorities_to_weights(priorities)

    assert find_weight_errors(_flat_config(*weights.values())) == []
