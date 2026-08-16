from advanced_python_lib.core.metaclasses import SingletonMeta


def test_singleton():
    class A(metaclass=SingletonMeta):
        pass

    a1 = A()
    a2 = A()
    assert a1 is a2
