with open('setup.py', 'r', encoding='utf-8') as f:
    s = f.read()

s = s.replace('version="0.2.0"', 'version="0.3.0"')

with open('setup.py', 'w', encoding='utf-8') as f:
    f.write(s)

print("setup.py: version -> 0.3.0")