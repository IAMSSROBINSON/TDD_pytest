import pytest

from alternate_case import alternate_case

def test_zero_args():
    with pytest.raises(TypeError):
        alternate_case()

def test_empty_string_returns_empty_string():
    assert(alternate_case("")) == ""
    
def test_white_space_character_returns_the_same():
    assert(alternate_case(" ")) == " "

def test_single_character_is_capital():
    assert(alternate_case("a")) == "A"
    assert(alternate_case("A")) == "A"
    
def test_consecutive_chars_alternate_case():
    assert(alternate_case("abcde")) == "AbCdE"
    
def test_single_word_alternates_case():
    assert(alternate_case("hello")) == "HeLlO"
    
def test_sentence_with_white_space_characters():
    assert(alternate_case("hello world")) == "HeLlO wOrLd"
    
def test_multi_word_and_multi_white_space_characters():
    assert(alternate_case("hello world hello world")) == "HeLlO wOrLd HeLlO wOrLd"
    
    
    
