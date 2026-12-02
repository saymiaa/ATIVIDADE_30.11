import unittest
from loja import calcular_total


class TestCalcularTotal(unittest.TestCase):

    def test_premium_com_desconto(self):
        self.assertEqual(calcular_total(250, "premium"), 225.00)

    def test_comum_com_desconto(self):
        self.assertEqual(calcular_total(300, "comum"), 285.00)

    def test_premium_abaixo_limite(self):
        self.assertEqual(calcular_total(199.99, "premium"), 199.99)

    def test_premium_no_limite(self):
        self.assertEqual(calcular_total(200, "premium"), 180.00)

    def test_comum_abaixo_limite(self):
        self.assertEqual(calcular_total(299.99, "comum"), 299.99)

    def test_valor_zero(self):
        with self.assertRaises(ValueError):
            calcular_total(0, "premium")

    def test_tipo_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(100, "vip")

    def test_valor_minimo_positivo(self):
        self.assertEqual(calcular_total(0.01, "premium"), 0.01)


if __name__ == "__main__":
    unittest.main()