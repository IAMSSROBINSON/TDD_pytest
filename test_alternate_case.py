import pytest

from alternate_case import alternate_case

def test_empty_string_returns_unchanged():
    assert(alternate_case("")) == ""
    assert(alternate_case(" ")) == " "
        
def test_first_character_is_upper():
    assert(alternate_case("a")) == "A"
    assert(alternate_case("A")) == "A"
    
def test_consecutive_chars_alternate_case():
    assert(alternate_case("abcde")) == "AbCdE"
    assert(alternate_case("hello")) == "HeLlO"

def test__white_space_characters_do_not_flip_case():
    assert(alternate_case("hello world")) == "HeLlO wOrLd"
    assert(alternate_case("hello world hello world")) == "HeLlO wOrLd HeLlO wOrLd"

def test_non_alpha_characters_do_not_alternate_case():
    assert(alternate_case("hello! world!")) == "HeLlO! wOrLd!"
    assert(alternate_case("h3llo! world!")) == "H3lLo! WoRlD!"
    

def test_zero_args():
    with pytest.raises(TypeError):
        alternate_case()

    
