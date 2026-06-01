from pathlib import Path
text = Path('app.py').read_text(encoding='utf-8')
needle = 'if mode_option == "Project Builder" and advanced:'
idx = text.find(needle)
print(idx)
print(repr(text[idx:idx+300]))
