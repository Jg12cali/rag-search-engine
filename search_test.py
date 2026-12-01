import pytest

from cli.lib.search import search_and_print_data


def test_one(capsys):
   search_and_print_data("Kaakha..Kaakha: The Police")
   captured = capsys.readouterr()
   assert "Kaakha..Kaakha: The Police" in captured.out
   


def test_two(capsys):
    search_and_print_data("Meiky\\u00fb monogatari")
    captured = capsys.readouterr()
    assert "Meiky\\u00fb monogatari" in captured.out
    


def test_three(capsys):
    search_and_print_data("Furious 6")
    captured = capsys.readouterr()
    assert "Furious 6" in captured.out


def test_four(capsys):
    search_and_print_data("furious fast")
    captured = capsys.readouterr()
    assert "Faster, Pussycat! Kill! Kill!" in captured.out
    