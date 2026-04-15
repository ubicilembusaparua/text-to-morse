# Morse Studio

A Streamlit web app that converts plain text to Morse code and decodes Morse back into text.

## Features
- Text to Morse conversion
- Morse to text decoding
- Clear word separation using ` / `
- Unsupported character and token warnings
- Polished UI ready for Streamlit Community Cloud deployment

## Project structure
- `app.py` - Streamlit interface
- `morse_converter.py` - Conversion logic
- `tests/test_morse_converter.py` - Unit tests
- `requirements.txt` - App dependencies

## Local setup
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run tests:
   ```bash
   python -m unittest discover -s tests
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## Example: text to Morse
Input:
```
Hello, World!
```

Output:
```
.... . .-.. .-.. --- --..-- / .-- --- .-. .-.. -.. -.-.--
```

## Example: Morse to text
Input:
```
.... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

Output:
```
HELLO WORLD
```

The platform installs dependencies from `requirements.txt` automatically.
