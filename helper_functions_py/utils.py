"""Input-parsing helpers for Advent of Code (Python counterpart of helper_functions_go)."""

from pathlib import Path


def get_input_as_string(filename):
    """Whole file as one string (trailing newline stripped)."""
    return Path(filename).read_text().rstrip("\n")


def get_input_as_string_array(filename):
    """One string per line."""
    return get_input_as_string(filename).splitlines()


def get_input_as_int_array(filename):
    """One integer per line."""
    return [int(line) for line in get_input_as_string_array(filename)]


def get_input_as_array_of_int_arrays(filename, sep=None):
    """Integers per line, split on whitespace (or on `sep`)."""
    return [[int(n) for n in line.split(sep)] for line in get_input_as_string_array(filename)]


def get_input_as_array_of_string_arrays(filename, sep=None):
    """Strings per line, split on whitespace (or on `sep`)."""
    return [line.split(sep) for line in get_input_as_string_array(filename)]


def get_input_as_grid(filename):
    """2D list of characters."""
    return [list(line) for line in get_input_as_string_array(filename)]


def get_input_as_blocks(filename):
    """Sections separated by blank lines, each as a list of lines."""
    return [block.splitlines() for block in get_input_as_string(filename).split("\n\n")]
