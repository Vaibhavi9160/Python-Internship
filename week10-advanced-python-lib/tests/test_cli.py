from advanced_python_lib.cli import main


def test_cli_without_arguments(capsys):
    main([])

    captured = capsys.readouterr()

    assert captured.out == ""


def test_cli_version(capsys):
    main(["--version"])

    captured = capsys.readouterr()

    assert captured.out.strip() == "0.1.0"