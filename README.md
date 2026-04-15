# Morse Studio (Streamlit)

A deployable Python Streamlit web app that converts plain text to Morse code and decodes Morse back into text.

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

## Deploy to Streamlit Community Cloud
1. Push this project to a GitHub repository.
2. Go to Streamlit Community Cloud and create a new app.
3. Select your repository and set main file path to `app.py`.
4. Deploy.

The platform installs dependencies from `requirements.txt` automatically.
