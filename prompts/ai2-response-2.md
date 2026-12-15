Line 100%, Branch 100% байсан ч зааг утгын нарийвчлал дутах үед mutation эсвэл хязгаарын алдаа далд үлдэж болно. Спецификацийн бүх зааг утгыг дахин тулгаж, дутуу байсан дээд/доод заагуудыг (40, 40.01, 45, 50, 50.01 болон бусад бүх талбарын ирмэг) шалгах нэмэлт тестүүдийг доор бичив.

Нэмэлт тестүүд (test_extra_boundaries.py)
Python
import pytest

# Өмнөх тестүүдийн хамт ажиллуулна:
# from lab13_target import gpa, letter_grade, scholarship, total_score


class TestExtraLetterGradeBoundaries:
    @pytest.mark.parametrize(
        ("score", "expected"),
        [
            (0.0, "F"),
            (59.9, "F"),
            (60.0, "D"),
            (69.9, "D"),
            (70.0, "C"),
            (79.9, "C"),
            (80.0, "B"),
            (89.9, "B"),
            (90.0, "A"),
            (99.99, "A"),
            (100.0, "A"),
        ],
    )
    def test_extra_letter_grade_edges(self, score, expected):
        assert letter_grade(score) == expected

    @pytest.mark.parametrize("invalid_score", [-0.001, -0.1, 100.001, 100.1])
    def test_extra_letter_grade_out_of_bounds(self, invalid_score):
        with pytest.raises(ValueError):
            letter_grade(invalid_score)


class TestExtraGpaBoundaries:
    @pytest.mark.parametrize(
        ("scores", "expected"),
        [
            ([0.0], 0.0),
            ([59.99], 0.0),
            ([60.0], 1.0),
            ([69.99], 1.0),
            ([70.0], 2.0),
            ([79.99], 2.0),
            ([80.0], 3.0),
            ([89.99], 3.0),
            ([90.0], 4.0),
            ([100.0], 4.0),
        ],
    )
    def test_extra_gpa_single_score_boundaries(self, scores, expected):
        assert gpa(scores) == pytest.approx(expected)

    @pytest.mark.parametrize("bad_scores", [[-0.01], [100.01], [100, -0.01]])
    def test_extra_gpa_invalid_edge_scores(self, bad_scores):
        with pytest.raises(ValueError):
            gpa(bad_scores)


class TestExtraScholarshipBoundaries:
    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation", "expected"),
        [
            # gpa=0.0 ба gpa=4.0 зааг
            (0.0, 15, False, 0),
            (4.0, 15, False, 100),
            (4.0, 14, False, 70),
            (4.0, 11, False, 50),
            (4.0, 0, False, 50),
            # Шагнал тус бүрийн яг зааг дээрх зөрчил vs зөрчилгүй
            (3.8, 15, True, 0),
            (3.4, 12, True, 0),
            (3.0, 0, True, 0),
            # gpa болон credits-ийн жижиг зөрүүний зааг
            (3.8, 15, False, 100),
            (3.799, 15, False, 70),
            (3.8, 14.99, False, 70),  # хэрэв float кредит орвол шалгах зааг
            (3.4, 12, False, 70),
            (3.399, 12, False, 50),
            (3.0, 0, False, 50),
            (2.999, 15, False, 0),
        ],
    )
    def test_extra_scholarship_edges(self, gpa_val, credits, has_violation, expected):
        assert scholarship(gpa_val, credits, has_violation) == expected

    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation"),
        [
            (-0.001, 10, False),
            (4.001, 10, False),
            (3.0, -0.01, False),
            (0.0, -1, True),
            (4.5, -1, True),
        ],
    )
    def test_extra_scholarship_invalid_edges(self, gpa_val, credits, has_violation):
        with pytest.raises(ValueError):
            scholarship(gpa_val, credits, has_violation)


class TestExtraTotalScoreBoundaries:
    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
        [
            # Lab-ийн дээд хүчинтэй зааг (40) болон бусад талбарын доод/дээд зааг
            (0, 40, 0, 0, 0, 40),
            (10, 0, 0, 0, 0, 10),
            (0, 0, 10, 0, 0, 10),
            (0, 0, 0, 10, 0, 10),
            (0, 0, 0, 0, 30, 30),
            (10, 40, 0, 0, 0, 50),
            (0, 40, 10, 10, 0, 60),
            (0, 40, 0, 0, 30, 70),
        ],
    )
    def test_extra_total_score_valid_edges(self, att, lab, quiz1, quiz2, exam, expected):
        result = total_score(att, lab, quiz1, quiz2, exam)
        assert result == pytest.approx(expected)
        assert 0 <= result <= 100

    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam"),
        [
            # Хэрэглэгчийн онцолсон lab зааг утгууд (40.01, 45, 50, 50.01) ба доод зааг
            (0, -0.01, 0, 0, 0),
            (0, 40.01, 0, 0, 0),
            (0, 45, 0, 0, 0),
            (0, 50, 0, 0, 0),
            (0, 50.01, 0, 0, 0),
            # Бусад талбарын нарийн ирмэгийн утгууд
            (-0.01, 0, 0, 0, 0),
            (10.01, 0, 0, 0, 0),
            (0, 0, -0.01, 0, 0),
            (0, 0, 10.01, 0, 0),
            (0, 0, 0, -0.01, 0),
            (0, 0, 0, 10.01, 0),
            (0, 0, 0, 0, -0.01),
            (0, 0, 0, 0, 30.01),
        ],
    )
    def test_extra_total_score_invalid_edges(self, att, lab, quiz1, quiz2, exam):
        with pytest.raises(ValueError):
            total_score(att, lab, quiz1, quiz2, exam