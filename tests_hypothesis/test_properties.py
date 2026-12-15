"""Хэсэг B: calc.py-ийн шинж чанарт суурилсан (property-based) тестүүд.

Шинж чанарын төрлүүд (Лекц 13-ын каталог):
  1. муж / инвариант        - gpa 0..4, scholarship {0,50,70,100}, total_score 0..100
  2. гаралтын олонлог       - letter_grade хүчинтэй олонлогт
  3. алдааны гэрээ          - letter_grade / gpa / scholarship / total_score ValueError
  4. метаморф               - gpa(жагсаалтыг холих) == gpa(жагсаалт)
  5. монотон                - letter_grade, scholarship(gpa), total_score(талбар)
  6. oracle (спектэй тулгах) - total_score == талбаруудын нийлбэр, letter_grade-ийн босго
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

GRADES = ["F", "D", "C", "B", "A"]  # өсөх дарааллаар
RANK = {g: i for i, g in enumerate(GRADES)}
# СПЕЦИФИКАЦИ: (доод, дээд) - calc.py-ийн docstring-оос
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
FIELDS = list(SPEC)

score_st = st.floats(min_value=0, max_value=100, allow_nan=False)
valid_fields = st.fixed_dictionaries(
    {k: st.floats(min_value=lo, max_value=hi, allow_nan=False) for k, (lo, hi) in SPEC.items()}
)


# ---- 1/2. letter_grade: гаралтын олонлог ----------------------------------
@given(score=score_st)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# ---- 5. монотон: оноо өсөхөд дүн буурахгүй --------------------------------
@given(a=score_st, b=score_st)
def test_letter_grade_monotone(a, b):
    lo, hi = sorted((a, b))
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# ---- 6. oracle: спекийн босгууд ------------------------------------------
@given(score=score_st)
def test_letter_grade_matches_spec_thresholds(score):
    if score >= 90:
        expected = "A"
    elif score >= 80:
        expected = "B"
    elif score >= 70:
        expected = "C"
    elif score >= 60:
        expected = "D"
    else:
        expected = "F"
    assert calc.letter_grade(score) == expected


# ---- 3. алдааны гэрээ: letter_grade мужаас гадуур ------------------------
@given(
    score=st.one_of(
        st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False),
        st.floats(min_value=100, exclude_min=True, allow_nan=False, allow_infinity=False),
    )
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---- 1. муж: gpa 0..4 ----------------------------------------------------
@given(scores=st.lists(score_st, min_size=1, max_size=30))
def test_gpa_within_0_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# ---- 4. метаморф: дарааллыг сольсон ч голч ижил --------------------------
@given(scores=st.lists(score_st, min_size=1, max_size=30), data=st.data())
def test_gpa_permutation_invariant(scores, data):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---- 1. инвариант: scholarship --------------------------------------------
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
    violation=st.booleans(),
)
def test_scholarship_output_set_and_violation_zero(g, credits, violation):
    result = calc.scholarship(g, credits, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


# ---- 5. монотон: голч өсөхөд тэтгэлэг буурахгүй --------------------------
@given(
    a=st.floats(min_value=0, max_value=4, allow_nan=False),
    b=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=40),
)
def test_scholarship_monotone_in_gpa(a, b, credits):
    lo, hi = sorted((a, b))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# ---- 3. алдааны гэрээ: scholarship ---------------------------------------
@given(
    bad_gpa=st.one_of(
        st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False),
        st.floats(min_value=4, exclude_min=True, allow_nan=False, allow_infinity=False),
    ),
    credits=st.integers(min_value=0, max_value=40),
    violation=st.booleans(),
)
def test_scholarship_bad_gpa_raises(bad_gpa, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(bad_gpa, credits, violation)


@given(credits=st.integers(max_value=-1), g=st.floats(min_value=0, max_value=4), v=st.booleans())
def test_scholarship_negative_credits_raises(credits, g, v):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, v)


# ---- 1/6. total_score: хүчинтэй оролтод муж 0..100 ба нийлбэр -----------
@given(fields=valid_fields)
def test_total_score_valid_is_sum_within_0_100(fields):
    result = calc.total_score(**fields)
    assert 0 <= result <= 100
    assert result == pytest.approx(sum(fields.values()))


# ---- 5/4. метаморф+монотон: нэг талбарыг нэмэгдүүлбэл нийт буурахгүй ------
@given(fields=valid_fields, field=st.sampled_from(FIELDS), frac=st.floats(0, 1))
def test_total_score_monotone_in_each_field(fields, field, frac):
    lo, hi = SPEC[field]
    bigger = dict(fields)
    bigger[field] = fields[field] + frac * (hi - fields[field])
    assert calc.total_score(**bigger) >= calc.total_score(**fields) - 1e-9


# ---- 3. АЛДААНЫ ГЭРЭЭ: талбар бүр, доод БА дээд заагийн гадна -------------
# Нэг талбарыг спекийн мужаас гадуур, бусдыг мужид нь үүсгэнэ.
def _out_of_range(field, side):
    lo, hi = SPEC[field]
    if side == "low":
        return st.floats(min_value=lo - 100, max_value=lo, exclude_max=True, allow_nan=False)
    return st.floats(min_value=hi, max_value=hi + 100, exclude_min=True, allow_nan=False)


def _contract_check(field, side):
    """Нэг талбарыг мужаас гадуур, бусдыг мужид нь үүсгэж ValueError шалгах тест буцаана."""
    @given(fields=valid_fields, bad=_out_of_range(field, side))
    def check(fields, bad):
        args = dict(fields)
        args[field] = bad
        with pytest.raises(ValueError):
            calc.total_score(**args)

    return check


@pytest.mark.parametrize("side", ["low", "high"])
@pytest.mark.parametrize("field", [f for f in FIELDS if f != "lab"])
def test_total_score_out_of_range_raises_for_each_field(field, side):
    _contract_check(field, side)()


def test_total_score_lab_low_raises():
    _contract_check("lab", "low")()


# lab-ийн ДЭЭД заагийн алдаа: calc.py `lab > 50` (спек 40). Hypothesis хумисан
# сөрөг жишээ lab=41.0 -ийг @example-ээр тогтоов (.hypothesis/ gitignore-д тул).
# Код засагдвал XPASS(strict) -> тест улаан болно.
@pytest.mark.xfail(strict=True, reason="calc.py: lab>50 шалгана, спек 0-40 (lab=41 ValueError өгөх ёстой)")
@example(
    fields={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0},
    bad=41.0,
)
@given(fields=valid_fields, bad=_out_of_range("lab", "high"))
def test_total_score_lab_high_raises(fields, bad):
    args = dict(fields)
    args["lab"] = bad
    with pytest.raises(ValueError):
        calc.total_score(**args)
