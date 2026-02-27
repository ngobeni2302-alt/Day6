import unittest
from io import StringIO
import sys
import syntax as fun


class TestFunctions(unittest.TestCase):

    # ---------- pseudo_range ----------
    def test_pseudo_range_function_exists(self):
        self.assertTrue(callable(getattr(fun, 'pseudo_range', None)),
                        "Function 'pseudo_range' is not defined")

    def test_pseudo_range_output(self):
        test_cases = [
            (3, ['1', '2', '3']),
            (5, ['1', '2', '3', '4', '5']),
            (1, ['1']),
            (7, ['1', '2', '3', '4', '5', '6', '7']),
            (10, ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'])
        ]

        for n, expected_output in test_cases:
            captured_output = StringIO()
            sys.stdout = captured_output

            fun.pseudo_range(n)

            sys.stdout = sys.__stdout__
            output = captured_output.getvalue().strip().split('\n')
            self.assertEqual(output, expected_output,
                             f"pseudo_range({n}) output incorrect")

    # ---------- do_not_panic ----------
    def test_do_not_panic_returns_correctly(self):
        test_cases = [
            (3, True), # 1+2+3 = 6
            (4, True), # 1+2+3+4 = 10
            (5, False), # 1+2+3+4+5 = 15 
            (6, False), # 1+2+3+4+5+6 = 21
            (7, True), # 1+2+3+4+5+6+7 = 28
            (8, True), # 1+2+3+4+5+6+7+8 = 36
            (10, False), # 1+2+3+4+5+6+7+8+9+10 = 45
        ]

        for n, expected in test_cases:
            result = fun.do_not_panic(n)
            self.assertEqual(result, expected,
                             f"do_not_panic({n}) returned wrong value")

    # ---------- countdown_even ----------
    def test_countdown_even_output(self):
        test_cases = [
            (10, ['10', '8', '6', '4', '2', '0']),
            (7, ['6', '4', '2', '0']),
            (5, ['4', '2', '0']),
            (8, ['8', '6', '4', '2', '0']),
            (0, ['0']),
            (1, ['0']),
            (15, ['14', '12', '10', '8', '6', '4', '2', '0'])
        ]

        for n, expected_output in test_cases:
            captured_output = StringIO()
            sys.stdout = captured_output

            fun.countdown_even(n)

            sys.stdout = sys.__stdout__
            output = captured_output.getvalue().strip().split('\n')
            self.assertEqual(output, expected_output,
                             f"countdown_even({n}) printed incorrect output")

    # ---------- password checks ----------
    def test_weak_password(self):
        self.assertEqual(fun.check_password("abc"), "Weak")
        self.assertEqual(fun.check_password("12345"), "Weak")

    def test_medium_password(self):
        self.assertEqual(fun.check_password("abc123"), "Medium")
        self.assertEqual(fun.check_password("password1"), "Medium")

    def test_strong_password(self):
        self.assertEqual(fun.check_password("abc123!"), "Strong")
        self.assertEqual(fun.check_password("P@ssw0rd#"), "Strong")

    def test_invalid_password(self):
        self.assertEqual(fun.check_password(""), "Invalid")

    # ---------- reverse_words ----------
    def test_reverse_words_function_exists(self):
        self.assertTrue(callable(getattr(fun, 'reverse_words', None)),
                        "Function 'reverse_words' is not defined")

    def test_reverse_words_output(self):
        self.assertEqual(fun.reverse_words("Hello World"), "World Hello")
        self.assertEqual(fun.reverse_words("  This   is  a test  "), "test a is This")

    def test_reverse_words_single_word(self):
        self.assertEqual(fun.reverse_words("Python"), "Python")

    def test_reverse_words_empty_string(self):
        self.assertEqual(fun.reverse_words(""), "")


if __name__ == "__main__":
    unittest.main()