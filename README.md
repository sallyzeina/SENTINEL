# SENTINEL
A password analyzer and generator made with Python.

I started this project to learn more about password security and get some hands-on experience with Python. It can check a password for common issues, give it a strength rating, and suggest ways to improve it.

It also has a password generator and a simple GUI made with CustomTkinter.

### What it does
- Checks password length and character variety.
- Looks for common passwords and predictable patterns.
- Calculates an estimated entropy value.
- Gives a strength score and recommendations.
- Generates passwords using Python's `secrets` module.

### Running it

Install CustomTkinter:

```
pip install customtkinter
```

Start the application:

```
python gui.py
```

To run the tests:

```
python -m pytest
```

### Tools
Python · CustomTkinter · Pytest

## Screenshots

**Password Analyzer**

![Password Analyzer](sentinel-screenshot1.png)

**Password Generator**

![Password Generator](sentinel-screenshot2.png)

**Note:** The strength score and entropy are estimates for learning purposes, not a guarantee that a password is secure.