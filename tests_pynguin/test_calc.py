#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_27 = calc_.scholarship(gpa_val=3.0, credits=True, has_violation=set())
    assert var_27 == 50


def test_1():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={})
    assert var_0 == 0
    var_1 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_1 == 0


def test_2():
    var_12 = calc_.letter_grade(score=False)
    assert var_12 == "F"


def test_3():
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=2, quiz1=811, quiz2={}, exam=True)


def test_4():
    var_11 = calc_.gpa(scores=(52,))
    assert var_11 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_5():
    var_11 = calc_.gpa(scores=(52,))
    assert var_11 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=865, credits=-715, has_violation=[])


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"+6)6\x9aC\xf6C\xd8\xa8\x95R")


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1437.89)


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2270,
            lab=complex(-1191.373, 2677.739576),
            quiz1=(),
            quiz2={},
            exam={"N+g<>Pu|-d`*D"},
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2419,
            lab=[False],
            quiz1=(),
            quiz2=False,
            exam=lambda *args, **kwargs: -1562,
        )


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-921.85,
            credits=b"\x11\xf3\x7f\xb8\xe1\xed\xf8Oe\xed\n<,\xa1f\x04\xf3\xfax",
            has_violation=b"6\xb0\x08\x81\x95\x14\x85fFe",
        )


def test_12():
    var_27 = calc_.scholarship(gpa_val=3.4, credits=3119.36, has_violation={})
    assert var_27 == 70
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_27, quiz1=True, quiz2=225, exam=506)


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=0, credits=-1051, has_violation="P8L(k@^nv-V~j/Iv,")


def test_14():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={})
    assert var_0 == 0


def test_15():
    var_0 = calc_.scholarship(
        gpa_val=False, credits=2556, has_violation=lambda *args, **kwargs: 714
    )
    assert var_0 == 0
    var_1 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_1 == 0


def test_16():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={})
    assert var_0 == 0
    var_1 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_1 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=var_0,
            quiz1=-1311.23,
            quiz2=complex(-1584.1257768, -1039.42154),
            exam=-1,
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"V\xf4\xc1")


def test_18():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`\x16\xa4C\x84\xde+\x05")


def test_19():
    var_27 = calc_.scholarship(gpa_val=3.4, credits=3119.36, has_violation={})
    assert var_27 == 70
    var_66 = calc_.letter_grade(score=var_27)
    assert var_66 == "C"


def test_20():
    var_13 = calc_.gpa(scores=b"D\x1c")
    assert var_13 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_15 = calc_.letter_grade(score=var_13)
    assert var_15 == "F"


def test_21():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-1504.38,
            quiz1=complex(-227.041, -1646.92052),
            quiz2=hash,
            exam=False,
        )


def test_22():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=-1405.53, exam={var_0, 3.4}
        )


def test_23():
    var_27 = calc_.scholarship(gpa_val=3.4, credits=3119.36, has_violation={})
    assert var_27 == 70


def test_24():
    var_27 = calc_.scholarship(gpa_val=True, credits=True, has_violation=True)
    assert var_27 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_27, quiz1=True, quiz2=225, exam=506)


def test_25():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={})
    assert var_0 == 0
    var_55 = calc_.scholarship(gpa_val=3.8, credits=2614, has_violation=var_0)
    assert var_55 == 100
