

import prep

def test_extract_first_three():
    assert prep.extract_first_three("abcdef") == "abc"

def test_extract_last_two():
    assert prep.extract_last_two("hello") == "lo"

def test_reverse_string():
    assert prep.reverse_string("abc") == "cba"

def test_skip_every_second():
    assert prep.skip_every_second("abcdef") == "ace"

def test_extract_middle():
    assert prep.extract_middle("ABCDEFG") == "CDEF"

def test_remove_vowels():
    assert prep.remove_vowels("hello world") == "hll wrld"

def test_count_digit_characters():
    assert prep.count_digit_characters("a1b2c3") == 3

def test_uppercase_everything():
    assert prep.uppercase_everything("hello") == "HELLO"

def test_format_hello():
    assert prep.format_hello("Sam") == "Hello, Sam!"

def test_slice_custom():
    assert prep.slice_custom("ABCDE") == "BCD"


def test_add_numbers():
    assert prep.add_numbers(2, 3) == 5

def test_is_even():
    assert prep.is_even(4) is True
    assert prep.is_even(5) is False

def test_get_max():
    assert prep.get_max([1, 5, 2]) == 5

def test_multiply_list():
    assert prep.multiply_list([2, 3, 4]) == 24

def test_filter_positive():
    assert prep.filter_positive([-2, 0, 5, 7, -1]) == [5, 7]
