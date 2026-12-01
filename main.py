import os

OUT = os.environ.get('MAKEFUN_OUT', '/output')
os.makedirs(OUT, exist_ok=True)

for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isfile(path) or os.path.islink(path):
        os.remove(path)
    elif os.path.isdir(path):
        import shutil
        shutil.rmtree(path)

ENTRY = "My noise-cancelling headphones muted my boss mid-sentence at 9:03 a.m., then helpfully transcribed 'you're fired' word for word."

assert isinstance(ENTRY, str)
assert 1 <= len(ENTRY) <= 160
assert ENTRY.strip() != ""

with open(os.path.join(OUT, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(ENTRY)
