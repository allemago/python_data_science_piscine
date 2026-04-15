# Python Data Science Piscine

> Project completed in January — as part of the Python Data Science Piscine.

A series of Python modules covering data science topics, built as part of the 42 piscine. Each module focuses on a different theme, from Python fundamentals to data manipulation and good coding practices.

---

## Structure

### `python_0_starting` — Python basics
First contact with Python: native types (lists, tuples, sets, dicts), date formatting, command-line argument handling, None/null types, Morse encoding, and a custom clone of `tqdm` that renders a progress bar in the terminal.

### `python_1_array` — NumPy and image processing
BMI calculation with NumPy, 2D array manipulation, and image processing: loading, zooming/cropping, transposing, and applying color filters (red, green, blue, grayscale, invert).

### `python_2_datatable` — Pandas and data visualization
Loading CSV files with pandas and exploring real-world datasets (life expectancy, population, GDP per capita). Charts are generated with matplotlib: life expectancy curves for France, population comparison between countries, and a life expectancy vs. income scatter plot.

### `python_3_oop` — Object-oriented programming
Inheritance, abstract classes, diamond inheritance — illustrated with characters inspired by Game of Thrones. Also includes a `calculator` class with overloaded Python operators (`+`, `-`, `*`, `/`) and a vector calculator with dot product and element-wise operations.

### `python_4_dod` — Decorators, closures and advanced typing
Statistics from scratch (mean, median, quartiles, standard deviation, variance), closures via the `outer` function, a `callLimit` decorator that restricts the number of times a function can be called, and dynamic class generation for a `Student` type using `dataclasses`.

---

## Languages and tools

- Python 3.10+
- NumPy, Pandas, Matplotlib
- Docker (some modules)

---

## Running the exercises

Each exercise lives in its own folder. Most can be run directly:

```bash
python3 ex00/my_file.py
```

Some modules include a `Dockerfile` and a `start.sh` or `run.sh` script to run the exercises in an isolated environment.
