# ft_package

A sample test package for learning Python packaging.

## Description

This package contains a simple utility function to count occurrences of an element in a list.

## Usage

```bash
python -m pip install build
python -m build
```

You can install this package using pip:
```bash
pip install ./dist/ft_package-0.0.1.tar.gz
```

Or using the wheel file:
```bash
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

## Functions

### count_in_list(lst, element)

Counts the number of occurrences of an element in a list.

**Parameters:**
- `lst` (list): The list to search in
- `element`: The element to count

**Returns:**
- `int`: Number of occurrences

## License

This project is licensed under the MIT License.

## Author

magrabko
