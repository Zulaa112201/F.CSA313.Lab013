"""AI 1 (Claude Sonnet 5.5) - 1-р шатны тестүүд: зааг утга, алдааны зам, parametrize."""
import pytest

import calc


# ---------- letter_grade ----------
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------- gpa ----------
def test_gpa_all_a():
    assert calc.gpa([95, 90, 100]) == 4.0


def test_gpa_all_f():
    assert calc.gpa([0, 10, 59]) == 0.0


def test_gpa_mixed():
    # A=4, B=3, C=2, D=1, F=0 -> (4+3+2+1+0)/5 = 2.0
    assert calc.gpa([95, 85, 75, 65, 30]) == pytest.approx(2.0)


def test_gpa_single_score():
    assert calc.gpa([85]) == 3.0


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([90, 101])


# ---------- scholarship ----------
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.8, 14, False, 70),   # credits хүрэхгүй -> 70
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 20, True, 0),
    ],
)
def test_scholarship_table(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.1, 10), (4.1, 10), (3.0, -1)],
)
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_invalid_input_even_with_violation():
    with pytest.raises(ValueError):
        calc.scholarship(5, 10, True)


# ---------- total_score ----------
def test_total_score_typical():
    assert calc.total_score(9, 35, 8, 7, 25) == 84


def test_total_score_max_and_min():
    assert calc.total_score(10, 40, 10, 10, 30) == 100
    assert calc.total_score(0, 0, 0, 0, 0) == 0


@pytest.mark.parametrize(
    "kwargs",
    [
        dict(att=-1, lab=0, quiz1=0, quiz2=0, exam=0),
        dict(att=11, lab=0, quiz1=0, quiz2=0, exam=0),
        dict(att=0, lab=-1, quiz1=0, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=-1, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=11, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=-1, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=11, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=0, exam=-1),
        dict(att=0, lab=0, quiz1=0, quiz2=0, exam=31),
    ],
)
def test_total_score_out_of_range(kwargs):
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)


# КОД СПЕКИЙГ ЗӨРЧСӨН: спек lab 0-40, calc.py `lab > 50` шалгана -> 41..50 ValueError өгөхгүй.
# AI-гийн хүлээлт зөв (спектэй таарна) тул тестийг УСТГАХГҮЙ, xfail(strict) болгов.
@pytest.mark.xfail(strict=True, reason="calc.py: lab>50 шалгана, спек 0-40")
def test_total_score_lab_41_raises():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


# ---------- 2-р шат: хамралтын дутуу мөр байгаагүй тул спекийн ЗААГ дээр нэмсэн ----------
@pytest.mark.parametrize("lab", [40, 40.0])
def test_total_score_lab_upper_bound_valid(lab):
    assert calc.total_score(0, lab, 0, 0, 0) == 40


@pytest.mark.xfail(strict=True, reason="calc.py: lab>50 шалгана, спек 0-40")
@pytest.mark.parametrize("lab", [40.01, 45, 50, 50.0])
def test_total_score_lab_between_40_and_50_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


def test_total_score_lab_above_50_raises():
    with pytest.raises(ValueError):
        calc.total_score(0, 50.01, 0, 0, 0)


@pytest.mark.parametrize(
    "field, ok_value",
    [("att", 10), ("quiz1", 10), ("quiz2", 10), ("exam", 30)],
)
def test_total_score_upper_bounds_inclusive(field, ok_value):
    kwargs = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    kwargs[field] = ok_value
    assert calc.total_score(**kwargs) == ok_value


def test_total_score_float_inputs():
    assert calc.total_score(9.5, 38.5, 7.25, 8.75, 27.0) == pytest.approx(91.0)


def test_gpa_boundary_scores_each_grade():
    assert calc.gpa([90, 80, 70, 60, 0]) == pytest.approx(2.0)


def test_scholarship_violation_overrides_top_tier():
    assert calc.scholarship(4.0, 30, True) == 0
