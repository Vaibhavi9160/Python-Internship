import os

from advanced_python_lib.core.context_managers import temp_chdir


def test_temp_chdir(tmp_path):
    p = tmp_path
    cur = os.getcwd()
    with temp_chdir(str(p)):
        assert os.getcwd() == str(p)
    assert os.getcwd() == cur
