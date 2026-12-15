# Лаборатори №13: Автомат тест үүсгэлт

- **Овог нэр:** Эрдэнэбаяр Номинзул
- **Оюутны код:** B242270082
- **Хичээл:** F.CSA313 Программ хангамжийн чанарын баталгаа ба тест (2026)

Нэг модуль ([`calc.py`](calc.py)) дээр Pynguin, Hypothesis, LLM гэсэн гурван аргаар тест үүсгэж, хамралт болон олсон алдааг нь харьцуулав.

## Орчин

```
$ python3 --version
Python 3.14.11
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

| Хэмжилт | Систем | Python |
|---|---|---|
| Pynguin, Hypothesis хамралт, AI 2 | Linux | 3.14.11 |
| Hypothesis алдааны гаралт, AI 1 (давталтын дараа) | Windows | 3.14.10 |

Тестүүдийг ажиллуулах:

```bat
py -3.14 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

---

## Хэсэг A: Pynguin

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 -v
```

| Тест | Line | Branch |
|---|---|---|
| 26 passed | 38/39 = **97.4%** | 29/30 = **96.7%** |

Гаралт: [`pynguin-run.txt`](results/pynguin-run.txt), [`pytest-pynguin.txt`](results/pytest-pynguin.txt), [`covpct-pynguin.txt`](results/covpct-pynguin.txt)

Хамрагдаагүй ганц мөр нь `calc.py:67`, `exam` мужаас гадуур үед ValueError өгдөг мөр.

### Үүссэн тестүүдийн ажиглалт

```python
def test_19():
    var_27 = calc_.scholarship(gpa_val=3.4, credits=3119.36, has_violation={})
    assert var_27 == 70
    var_66 = calc_.letter_grade(score=var_27)
    assert var_66 == "C"
```

- `test_19`: эхлээд `scholarship(3.4, 3119.36, {})` дуудаад 70 гарсан, дараа нь тэр 70-аа `letter_grade`-д өгөөд `"C"` гэж шалгасан. Тэтгэлгийн хувийг оноо болгож өгч байгаа нь утгагүй, зүгээр л хамралт нэмж байна.
- `test_20`: `gpa(b"D\x1c")` гэж byte өгсөн. Энэ нь 68 ба 28 гэсэн хоёр оноо болж, голч нь 0.5 гарсан. Хүн бол ийм оролт бичихгүй.
- `test_12`: `total_score`-д `lab=70`, `quiz2=225`, `exam=506` гэж гурван буруу утга зэрэг өгсөн. ValueError гарсан ч аль талбараас болсныг мэдэх боломжгүй.

Assertion-ууд нь кодын одоо буцааж байгаа утгыг л бичиж авсан, өөрөөр хэлбэл regression тест. Хүний бичсэн тестээс ялгаатай нь нэр нь юу шалгаж байгаагаа хэлдэггүй, оролт нь санамсаргүй.

Энэ удаагийн ажиллуулалтад `xfail(strict=True)`-тэй тест гараагүй. Pynguin үүнийг ValueError биш, жишээ нь TypeError шиг хүлээгээгүй exception гарсан тестэд тавьдаг. Тэр оролт дээр код унасан гэсэн үг болохоос спецификацийн алдаа олсон гэсэн үг биш.

### Нуугдсан алдааг олсон уу?

**Үгүй.** Алдаа нь `lab` 40-өөс их, 50 хүртэл байхад ValueError гарахгүй байгаа явдал. Pynguin-ий тестүүд дотор зөвхөн `lab`-ийг энэ мужид өгсөн тохиолдол байхгүй, тиймээс алдаатай үр дүнг «зөв» гэж хадгалсан тест ч алга. `lab=45` өгсөн байсан ч Pynguin 45 гэсэн хариуг зөв гэж бичих байсан, учир нь спецификацийг уншдаггүй. 97.4% хамралт нь мөрүүд ажилласныг харуулна, код зөв гэдгийг биш.

---

## Хэсэг B: Hypothesis

Файл: [`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py)

| Тест | Line | Branch |
|---|---|---|
| 22 passed, 1 xfailed | 39/39 = **100.0%** | 30/30 = **100.0%** |

Гаралт: [`pytest-hypothesis.txt`](results/pytest-hypothesis.txt), [`hypothesis-bug.txt`](results/hypothesis-bug.txt)

### Шинж чанарууд

| Төрөл | Жишээ тест |
|---|---|
| Муж / инвариант | `test_gpa_within_0_4`, `test_total_score_valid_is_sum_within_0_100` |
| Гаралтын олонлог | `test_letter_grade_in_valid_set` |
| Алдааны гэрээ | `test_total_score_out_of_range_raises_for_each_field` |
| Метаморф | `test_gpa_permutation_invariant` |
| Монотон | `test_letter_grade_monotone`, `test_scholarship_monotone_in_gpa` |
| Oracle | `test_letter_grade_matches_spec_thresholds` |

`total_score`-ийн алдааны гэрээг талбар бүрийн доод ба дээд талд шалгасан: нэг талбар мужаас гадуур, бусад нь мужид.

### Нуугдсан алдааг олсон уу?

**Тийм.** Сөрөг жишээ:

```
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing explicit example: test_total_score_lab_high_raises(
E           fields={'att': 0.0, 'lab': 0.0, 'quiz1': 0.0, 'quiz2': 0.0, 'exam': 0.0},
E           bad=41.0,
E       )
```

Спецификацид лаб 0-40 гэж байгаа ч код `lab > 50` гэж шалгадаг. Тийм болохоор `lab=41` өгөхөд ValueError гарахгүй. Сөрөг жишээг `@example`-ээр тогтоож, `xfail(strict=True)` тавьсан. `calc.py`-г засаагүй.

---

## Хэсэг C: LLM

Prompt-ууд: [`prompts/`](prompts)

### AI 1: Claude Sonnet 5.5

| Үе | Тест | Line | Branch |
|---|---|---|---|
| Давталтын өмнө | 47 passed, 1 failed | 100.0% | 100.0% |
| Давталтын дараа | 57 passed, 5 xfailed | 100.0% | 100.0% |

Гаралт: [`pytest-ai1-before.txt`](results/pytest-ai1-before.txt), [`pytest-ai1-after.txt`](results/pytest-ai1-after.txt)

Хамралт эхнээсээ 100% байсан тул давталтад Missing мөрийн оронд спецификацийн заагуудаар тест нэмүүлсэн.

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| `test_total_score_out_of_range[kwargs3]` (`lab=41`) | `Failed: DID NOT RAISE <class 'ValueError'>` | Код | Устгаагүй. `test_total_score_lab_41_raises` болгож салгаад `xfail(strict=True)` тавьсан |

Давталтаар нэмсэн `lab` = 40.01, 45, 50, 50.0 гэсэн 4 тохиолдол мөн ижил алдааг барьсан тул `xfail(strict=True)`-тэй.

**Нуугдсан алдааг олсон уу?** Тийм. Docstring дахь спецификацийг хамт өгсөн болохоор AI `lab` 0-40 гэдгийг мэдсэн. Зөвхөн кодыг өгсөн бол `lab > 50`-ийг зөв гэж бодох магадлалтай байсан.

### AI 2: Gemini

| Үе | Тест | Line | Branch |
|---|---|---|---|
| Давталтын өмнө | 57 passed, 1 failed | 100.0% | 100.0% |
| Давталтын дараа | 123 passed, 4 xfailed | 100.0% | 100.0% |

Гаралт: [`pytest-ai2-before.txt`](results/pytest-ai2-before.txt), [`pytest-ai2-after.txt`](results/pytest-ai2-after.txt)

Давталтад 69 тест нэмэгдсэн ([`test_extra_boundaries.py`](tests_ai2/test_extra_boundaries.py)). Хамралт өмнө нь 100% байсан тул өөрчлөгдөөгүй, харин алдааг барьдаг тест 1-ээс 4 болсон.

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| `test_out_of_range_component_raises_value_error[5-40.1-5-5-15]` | `Failed: DID NOT RAISE <class 'ValueError'>` | Код | Устгаагүй, `xfail(strict=True)` тавьсан |
| `test_extra_total_score_invalid_edges` (`lab` = 40.01, 45, 50) | Мөн адил | Код | Устгаагүй, `xfail(strict=True)` тавьсан |

**Нуугдсан алдааг олсон уу?** Тийм. Тест бичихээс гадна `lab > 50` нь спецификацийн 0-40-тэй зөрж байгааг тайлбартаа шууд нэрлэсэн.

---

## Харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 97.4 | 96.7 | **Үгүй**, кодын одоогийн үр дүнг л бичиж авсан |
| Hypothesis | 100.0 | 100.0 | **Тийм**, `lab=41` |
| AI 1 (Claude Sonnet 5.5) | 100.0 | 100.0 | **Тийм**, `lab=41` |
| AI 2 (Gemini) | 100.0 | 100.0 | **Тийм**, `lab=40.1` |

## Дүгнэлт

Pynguin хамгийн бага хүч шаардсан: нэг команд ажиллуулаад 26 тест, 97.4% мөрийн хамралт гарсан. Гэхдээ үүсгэсэн тестүүд нь уншихад төвөгтэй, нуугдсан алдааг олоогүй. Учир нь кодын буцаасан утгыг л зөв гэж бичдэг, спецификацийг мэддэггүй. Hypothesis дээр шинж чанараа өөрөө бодож бичих хэрэгтэй болдог ч `lab=41` гэсэн хамгийн энгийн сөрөг жишээг гаргаж өгсөн нь алдаа хаана байгааг шууд харуулсан. Хоёр AI хоёулаа зааг утгын тест хурдан бичиж, docstring дахь 0-40 гэсэн заалтаас алдааг олсон. Харин тестийг нь заавал ажиллуулж, улаан гарсан бүрийг спецификацитай тулгах шаардлагатай. Pynguin 97.4% хамралттай мөртлөө алдааг алдсан, тэгэхээр хамралт өндөр байх нь алдаа олдоно гэсэн үг биш. Лекц 9, 11-д үзсэнчлэн хамралт нь мөр ажилласныг л хэмжинэ, үр дүн зөв эсэхийг тестийн assertion шийднэ. Спецификацигүй хуучин кодыг өөрчлөхийн өмнө одоогийн ажиллагааг нь хадгалах тест хэрэгтэй бол Pynguin тохиромжтой. Дүрэм нь тодорхой, тооцоолол ихтэй төсөлд зааг утгыг AI-аар бичүүлээд, чухал дүрмүүдийг Hypothesis-ээр шалгах нь дээр.

## Бүтэц

```
calc.py             бай модуль, өөрчлөөгүй
tests_pynguin/      Хэсэг A
tests_hypothesis/   Хэсэг B
tests_ai1/          Хэсэг C, AI 1
tests_ai2/          Хэсэг C, AI 2
prompts/            AI-д өгсөн prompt-ууд
results/            pytest болон хамралтын гаралт
```
