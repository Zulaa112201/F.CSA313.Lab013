Өгөгдсөн спецификаци (docstring)-д суурилсан, зааг утгууд (boundary values), алдааны замууд (error paths) болон @pytest.mark.parametrize ашигласан орчин үеийн pytest тестүүдийг доор бичив.

Модульд илэрсэн зориудаар суулгасан алдаа
total_score функц дээр спецификацид заасан хязгаартай зөрөх алдаа байна:

Спецификаци: Лабын оноо 0-40 хооронд, нийт оноо үргэлж 0-100 хооронд байна.

Кодын алдаа: if lab < 0 or lab > 50: гэж бичигдсэн тул 40-өөс их (40.01–50) утгад ValueError шидэхгүй ба нийт оноо 100-аас давах боломжтой. Доорх тестүүдэд энэ зааг/алдааны нөхцөлийг шууд шалгахаар тусгав.

test_grading_and_scholarship.py
Python
import pytest

# Өөрийн модулийн нэрээр солино уу, жишээ нь:
# from lab13_target import gpa, letter_grade, scholarship, total_score


class TestLetterGrade:
    @pytest.mark.parametrize(
        ("score", "expected"),
        [
            (0, "F"),
            (59.99, "F"),
            (60, "D"),
            (69.99, "D"),
            (70, "C"),
            (79.99, "C"),
            (80, "B"),
            (89.99, "B"),
            (90, "A"),
            (100, "A"),
            (85.5, "B"),
        ],
    )
    def test_valid_boundaries_and_values(self, score, expected):
        assert letter_grade(score) == expected

    @pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 200])
    def test_out_of_range_raises_value_error(self, invalid_score):
        with pytest.raises(ValueError, match="0-100"):
            letter_grade(invalid_score)


class TestGpa:
    @pytest.mark.parametrize(
        ("scores", "expected"),
        [
            ([100], 4.0),
            ([0], 0.0),
            ([95, 85, 75, 65, 50], 2.0),  # (4 + 3 + 2 + 1 + 0) / 5 = 2.0
            ([90, 80], 3.5),  # (4 + 3) / 2 = 3.5
            ([59.99, 60], 0.5),  # (0 + 1) / 2 = 0.5
        ],
    )
    def test_gpa_calculations(self, scores, expected):
        assert gpa(scores) == pytest.approx(expected)

    def test_empty_list_raises_value_error(self):
        with pytest.raises(ValueError):
            gpa([])

    @pytest.mark.parametrize("bad_scores", [[-1], [101], [90, 150]])
    def test_invalid_score_in_list_propagates_value_error(self, bad_scores):
        with pytest.raises(ValueError):
            gpa(bad_scores)


class TestScholarship:
    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation", "expected"),
        [
            # Зөрчилтэй үед бусад нөхцөл хангагдсан ч 0
            (4.0, 20, True, 0),
            (3.9, 18, True, 0),
            # 100% тэтгэлэг: gpa >= 3.8 ба credits >= 15
            (3.8, 15, False, 100),
            (4.0, 24, False, 100),
            # 3.8 хүрэхгүй эсвэл кредит 15 хүрэхгүй бол дараагийн шатлал руу орно
            (3.79, 15, False, 70),
            (3.8, 14, False, 70),
            # 70% тэтгэлэг: gpa >= 3.4 ба credits >= 12
            (3.4, 12, False, 70),
            (3.7, 12, False, 70),
            # 3.4 хүрэхгүй эсвэл кредит 12 хүрэхгүй бол 3.0+ шалгалт руу орно
            (3.39, 12, False, 50),
            (3.6, 11, False, 50),
            # 50% тэтгэлэг: gpa >= 3.0 (кредит бага байж болно)
            (3.0, 0, False, 50),
            (3.2, 5, False, 50),
            # 3.0-аас доош бол 0
            (2.99, 20, False, 0),
            (0.0, 0, False, 0),
        ],
    )
    def test_scholarship_tiers_and_boundaries(self, gpa_val, credits, has_violation, expected):
        assert scholarship(gpa_val, credits, has_violation) == expected

    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation"),
        [
            (-0.01, 15, False),
            (4.01, 15, False),
            (3.5, -1, False),
            (-1.0, -5, True),
        ],
    )
    def test_invalid_inputs_raise_value_error(self, gpa_val, credits, has_violation):
        with pytest.raises(ValueError):
            scholarship(gpa_val, credits, has_violation)


class TestTotalScore:
    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
        [
            (0, 0, 0, 0, 0, 0),
            (10, 40, 10, 10, 30, 100),
            (5, 20, 7, 8, 15, 55),
            (10.0, 40.0, 10.0, 10.0, 30.0, 100.0),
        ],
    )
    def test_valid_boundary_scores(self, att, lab, quiz1, quiz2, exam, expected):
        total = total_score(att, lab, quiz1, quiz2, exam)
        assert total == pytest.approx(expected)
        assert 0 <= total <= 100

    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam"),
        [
            # Ирц (0-10)
            (-0.1, 20, 5, 5, 15),
            (10.1, 20, 5, 5, 15),
            # Лаб (спецификацид 0-40; одоогийн кодод >50 дээр л унана)
            (5, -0.1, 5, 5, 15),
            (5, 40.1, 5, 5, 15),  # Зориудаар суулгасан алдааг илрүүлэх тест
            # Сорил 1 (0-10)
            (5, 20, -0.1, 5, 15),
            (5, 20, 10.1, 5, 15),
            # Сорил 2 (0-10)
            (5, 20, 5, -0.1, 15),
            (5, 20, 5, 10.1, 15),
            # Шалгалт (0-30)
            (5, 20, 5, 5, -0.1),
            (5, 20, 5, 5, 30.1),
        ],
    )
    def test_out_of_range_component_raises_value_error(self, att, lab, quiz1, quiz2, exam):
        with pytest.raises(ValueError):
            total_score(att, lab, quiz1, quiz2, exam)
Тест ажиллуулах жишээ
Bash
pytest -v test_grading_and_scholarship.py
lab=40.1 орж ирэхэд total_score функц ValueError шидэхгүй тул test_out_of_range_component_raises_value_error тест унаж, суулгасан алдааг шууд барьж авна.