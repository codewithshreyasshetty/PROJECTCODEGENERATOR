from pathlib import Path
import re
p = Path('app.py')
text = p.read_text(encoding='utf-8')
pattern = re.compile(r'(if mode_option == "Project Builder" and advanced:\n)([ \t]*if include_auth:[\s\S]*?if include_tests:[\s\S]*?enhanced_prompt \+= "\\n- Include example unit tests as comments"\n)')
replace = r'\1                    if include_auth:\n                        enhanced_prompt += "\\n- Include authentication route placeholders (login, register, logout)"\n                    if include_db:\n                        enhanced_prompt += "\\n- Add detailed database schema comments"\n                    if include_tests:\n                        enhanced_prompt += "\\n- Include example unit tests as comments"\n'
new_text, count = pattern.subn(replace, text, count=1)
if count == 0:
    print('no match')
else:
    p.write_text(new_text, encoding='utf-8')
    print('patched', count)
