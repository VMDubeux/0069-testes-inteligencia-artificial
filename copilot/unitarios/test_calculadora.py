import pytest
from math import pi
from calculadora import Calculator


class TestCalculator:
    """Testes unitários para a classe Calculator."""
    
    @pytest.fixture
    def calc(self):
        """Fixture que fornece uma instância da calculadora."""
        return Calculator()
    
    # Testes para o método add
    class TestAdd:
        def test_add_positive_numbers(self, calc):
            """Testa adição de dois números positivos."""
            assert calc.add(2, 3) == 5
        
        def test_add_negative_numbers(self, calc):
            """Testa adição de dois números negativos."""
            assert calc.add(-2, -3) == -5
        
        def test_add_mixed_numbers(self, calc):
            """Testa adição de números positivos e negativos."""
            assert calc.add(10, -5) == 5
        
        def test_add_with_zero(self, calc):
            """Testa adição com zero."""
            assert calc.add(5, 0) == 5
        
        def test_add_float_numbers(self, calc):
            """Testa adição de números float."""
            assert calc.add(2.5, 3.5) == 6.0
    
    # Testes para o método sub
    class TestSub:
        def test_sub_positive_numbers(self, calc):
            """Testa subtração de dois números positivos."""
            assert calc.sub(10, 3) == 7
        
        def test_sub_negative_numbers(self, calc):
            """Testa subtração de dois números negativos."""
            assert calc.sub(-10, -3) == -7
        
        def test_sub_mixed_numbers(self, calc):
            """Testa subtração de números positivos e negativos."""
            assert calc.sub(10, -5) == 15
        
        def test_sub_with_zero(self, calc):
            """Testa subtração com zero."""
            assert calc.sub(5, 0) == 5
        
        def test_sub_float_numbers(self, calc):
            """Testa subtração de números float."""
            assert calc.sub(5.5, 2.3) == pytest.approx(3.2)
    
    # Testes para o método mul
    class TestMul:
        def test_mul_positive_numbers(self, calc):
            """Testa multiplicação de dois números positivos."""
            assert calc.mul(3, 4) == 12
        
        def test_mul_negative_numbers(self, calc):
            """Testa multiplicação de dois números negativos."""
            assert calc.mul(-3, -4) == 12
        
        def test_mul_mixed_numbers(self, calc):
            """Testa multiplicação de números positivos e negativos."""
            assert calc.mul(3, -4) == -12
        
        def test_mul_by_zero(self, calc):
            """Testa multiplicação por zero."""
            assert calc.mul(5, 0) == 0
        
        def test_mul_float_numbers(self, calc):
            """Testa multiplicação de números float."""
            assert calc.mul(2.5, 4) == 10.0
    
    # Testes para o método div
    class TestDiv:
        def test_div_positive_numbers(self, calc):
            """Testa divisão de dois números positivos."""
            assert calc.div(10, 2) == 5
        
        def test_div_negative_numbers(self, calc):
            """Testa divisão de dois números negativos."""
            assert calc.div(-10, -2) == 5
        
        def test_div_mixed_numbers(self, calc):
            """Testa divisão de números positivos e negativos."""
            assert calc.div(10, -2) == -5
        
        def test_div_float_result(self, calc):
            """Testa divisão que resulta em float."""
            assert calc.div(10, 3) == pytest.approx(3.333333, rel=1e-5)
        
        def test_div_by_zero_raises_error(self, calc):
            """Testa que divisão por zero levanta ZeroDivisionError."""
            with pytest.raises(ZeroDivisionError, match="Divisão por zero"):
                calc.div(10, 0)
        
        def test_div_float_by_zero_raises_error(self, calc):
            """Testa que divisão float por zero levanta ZeroDivisionError."""
            with pytest.raises(ZeroDivisionError, match="Divisão por zero"):
                calc.div(5.5, 0)
    
    # Testes para o método pow
    class TestPow:
        def test_pow_positive_numbers(self, calc):
            """Testa potência com números positivos."""
            assert calc.pow(2, 3) == 8
        
        def test_pow_with_zero_exponent(self, calc):
            """Testa potência com expoente zero."""
            assert calc.pow(5, 0) == 1
        
        def test_pow_with_one_base(self, calc):
            """Testa potência com base 1."""
            assert calc.pow(1, 10) == 1
        
        def test_pow_negative_exponent(self, calc):
            """Testa potência com expoente negativo."""
            assert calc.pow(2, -2) == pytest.approx(0.25)
        
        def test_pow_float_base(self, calc):
            """Testa potência com base float."""
            assert calc.pow(2.5, 2) == pytest.approx(6.25)
        
        def test_pow_negative_base_even_exponent(self, calc):
            """Testa potência com base negativa e expoente par."""
            assert calc.pow(-2, 2) == 4
        
        def test_pow_negative_base_odd_exponent(self, calc):
            """Testa potência com base negativa e expoente ímpar."""
            assert calc.pow(-2, 3) == -8
    
    # Testes para o método sqrt
    class TestSqrt:
        def test_sqrt_perfect_square(self, calc):
            """Testa raiz quadrada de um quadrado perfeito."""
            assert calc.sqrt(4) == 2
        
        def test_sqrt_zero(self, calc):
            """Testa raiz quadrada de zero."""
            assert calc.sqrt(0) == 0
        
        def test_sqrt_one(self, calc):
            """Testa raiz quadrada de 1."""
            assert calc.sqrt(1) == 1
        
        def test_sqrt_non_perfect_square(self, calc):
            """Testa raiz quadrada de um número não-perfeito."""
            assert calc.sqrt(2) == pytest.approx(1.414213, rel=1e-5)
        
        def test_sqrt_large_number(self, calc):
            """Testa raiz quadrada de número grande."""
            assert calc.sqrt(10000) == 100
        
        def test_sqrt_float_number(self, calc):
            """Testa raiz quadrada de número float."""
            assert calc.sqrt(6.25) == 2.5
        
        def test_sqrt_negative_number_raises_error(self, calc):
            """Testa que raiz quadrada de número negativo levanta ValueError."""
            with pytest.raises(ValueError, match="Raiz quadrada de número negativo"):
                calc.sqrt(-1)
        
        def test_sqrt_very_negative_number_raises_error(self, calc):
            """Testa que raiz quadrada de número muito negativo levanta ValueError."""
            with pytest.raises(ValueError, match="Raiz quadrada de número negativo"):
                calc.sqrt(-100)
    
    # Testes para o método sin
    class TestSin:
        def test_sin_zero(self, calc):
            """Testa seno de zero."""
            assert calc.sin(0) == pytest.approx(0)
        
        def test_sin_pi_half(self, calc):
            """Testa seno de pi/2 (90 graus)."""
            assert calc.sin(pi / 2) == pytest.approx(1)
        
        def test_sin_pi(self, calc):
            """Testa seno de pi (180 graus)."""
            assert calc.sin(pi) == pytest.approx(0, abs=1e-10)
        
        def test_sin_negative_pi_half(self, calc):
            """Testa seno de -pi/2 (-90 graus)."""
            assert calc.sin(-pi / 2) == pytest.approx(-1)
        
        def test_sin_pi_sixth(self, calc):
            """Testa seno de pi/6 (30 graus)."""
            assert calc.sin(pi / 6) == pytest.approx(0.5)
    
    # Testes para o método cos
    class TestCos:
        def test_cos_zero(self, calc):
            """Testa cosseno de zero."""
            assert calc.cos(0) == pytest.approx(1)
        
        def test_cos_pi_half(self, calc):
            """Testa cosseno de pi/2 (90 graus)."""
            assert calc.cos(pi / 2) == pytest.approx(0, abs=1e-10)
        
        def test_cos_pi(self, calc):
            """Testa cosseno de pi (180 graus)."""
            assert calc.cos(pi) == pytest.approx(-1)
        
        def test_cos_negative_pi(self, calc):
            """Testa cosseno de -pi (-180 graus)."""
            assert calc.cos(-pi) == pytest.approx(-1)
        
        def test_cos_pi_third(self, calc):
            """Testa cosseno de pi/3 (60 graus)."""
            assert calc.cos(pi / 3) == pytest.approx(0.5)
