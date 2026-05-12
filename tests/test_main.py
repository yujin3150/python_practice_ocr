from python_practice_ocr.main import main


def test_main_prints_welcome(capfd):
    main()
    captured = capfd.readouterr()
    assert "Welcome to python_practice_ocr!" in captured.out
