from app.calculator import calculator

def test_calculator_addition(monkeypatch, capsys):
    inputs = iter(["2 + 3", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Result: 5.0" in captured.out

def test_calculator_subtraction(monkeypatch, capsys):
    inputs = iter(["5 - 3", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Result: 2.0" in captured.out

def test_calculator_multiplication(monkeypatch, capsys):
    inputs = iter(["4 * 2", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Result: 8.0" in captured.out

def test_calculator_division(monkeypatch, capsys):
    inputs = iter(["8 / 2", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Result: 4.0" in captured.out

def test_calculator_division_by_zero(monkeypatch, capsys):
    inputs = iter(["5 / 0", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Cannot divide by zero." in captured.out

def test_calculator_invalid_operator(monkeypatch, capsys):
    inputs = iter(["4 ^ 2", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Invalid operator. Please use +, -, *, or /." in captured.out

def test_calculator_invalid_format(monkeypatch, capsys):
    inputs = iter(["invalid input", "exit"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    calculator()
    captured = capsys.readouterr()
    assert "Invalid input format. Please enter in the format: value1 operator value2" in captured.out