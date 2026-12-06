from hello import hello

def test_default():
    assert hello() == "hello, world"

def test_argument():
    for name in ['ajay', 'vijay', 'anmol']:
        assert hello(name) == f"hello, {name}"


# ajayprasadverma@Ajays-MacBook-Air 05_unit_tests % pytest test