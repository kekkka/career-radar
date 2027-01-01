import unittest
from radar_experience import experience, header_experience, explicit_duration_label
from radar_lifecycle import posting_experience


class ExperienceRangeTests(unittest.TestCase):
    def test_explicit_header_range(self):
        for label in ('Опыт работы: 1–3 года', 'Опыт: 2 года', 'Experience: 1-2 years'):
            with self.subTest(label=label):
                self.assertEqual(header_experience(['Product Manager', label], 'Product Manager')[0], 'POSSIBLE_MATCH')

    def test_split_header(self):
        self.assertEqual(header_experience(['Product Manager', 'Опыт работы', '1–3 года'], 'Product Manager')[0], 'POSSIBLE_MATCH')

    def test_bare_duration_not_header(self):
        self.assertEqual(header_experience(['Product Manager', '2 года'], 'Product Manager')[0], 'UNKNOWN')

    def test_strict_minimum(self):
        for label in ('Опыт: 3 года', 'Опыт работы: 3–5 лет', 'Опыт: более 2 лет'):
            with self.subTest(label=label):
                self.assertEqual(explicit_duration_label(label)[0], 'REVIEW_3_PLUS')

    def test_structured_field(self):
        self.assertEqual(posting_experience([{'experienceRequirements': '1–3 года'}])[0], 'POSSIBLE_MATCH')
        self.assertEqual(posting_experience([{'experienceRequirements': '3–5 лет'}])[0], 'REVIEW_3_PLUS')

    def test_no_experience(self):
        self.assertEqual(experience('Опыт работы не требуется')[0], 'POSSIBLE_MATCH')

    def test_unrelated_duration(self):
        self.assertEqual(explicit_duration_label('Компания работает 2 года')[0], 'UNKNOWN')

    def test_optional(self):
        self.assertEqual(experience('Опыт от 3 лет будет преимуществом')[0], 'UNKNOWN')


    def test_role_variants_and_parenthetical_domains(self):
        for text in (
            'Опыт работы Product Manager / Product Owner от 2 лет',
            'Опыт развития цифровых продуктов (маркетплейсы, e-commerce) от 2 лет',
            'Опыт от 2-х лет',
        ):
            with self.subTest(text=text):
                self.assertEqual(experience(text)[0], 'POSSIBLE_MATCH')

    def test_real_employer_requirement_patterns(self):
        # Paraphrased public Cian and Aviasales requirements, 2026-12-10.
        for text in (
            'Имеет опыт работы в роли продуктового/data аналитика в цифровых продуктах (онлайн-сервисы, e-commerce, маркетплейсы) от 3 лет',
            'Опыт продуктового или data-аналитика в цифровых продуктах от 3 лет',
            'Опыт в роли аналитика данных/продуктового аналитика от 4-5 лет',
            'Опыт от 3-х лет',
        ):
            with self.subTest(text=text):
                self.assertEqual(experience(text)[0], 'REVIEW_3_PLUS')

    def test_required_and_optional_are_distinct(self):
        self.assertEqual(experience('Опыт от 2 лет; опыт от 3 лет будет преимуществом')[0], 'POSSIBLE_MATCH')
        self.assertEqual(experience('Компания работает 2 года')[0], 'UNKNOWN')


if __name__ == '__main__':
    unittest.main()
