from convert import convert
import pytest

def test_converstion():
    assert convert(1) == 149597870700
    assert convert(50) == (149597870700 * 50)


def test_error():
    with pytest.raises(TypeError):
        convert("1")

def test_float_conversion():
    #***** pytest.approx, abs=0.1 (plus or minus 0.1 error tolerance)
    # pytest.approx =  with small tolerance because decimals may not be exactly equal 
    # convert = allows rouding errors for converted floating-point values 
    assert convert(0.001) == pytest.approx(149597870.691, abs=0.1) 
    assert 0.1 + 0.2 == pytest.approx(0.3)
