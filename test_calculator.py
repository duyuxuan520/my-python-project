from calculator import add, subtract, multiply, divide

def test_add_positive():
    # 验证正数加法
    assert add(2, 3) == 5

def test_add_negative():
    # 验证负数加法
    assert add(-1, 1) == 0

def test_multiply_positive():
    # 验证正数乘法
    assert multiply(3, 4) == 12

def test_multiply_zero():
    # 验证乘0
    assert multiply(2, 0) == 0
