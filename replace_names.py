import os, glob

folder = r'c:\Users\Admin\Downloads\balloon aura'
files = glob.glob(os.path.join(folder, '*.html'))

replacements = [
    ('<strong class="aura-word">AURA</strong> <em class="balloon-word">BALLOON</em>',
     '<strong class="aura-word">DREAMY</strong> <em class="balloon-word">MOMENTS</em>'),
    ('Aura Balloon Decor', 'Dreamy Moments Decor'),
    ('Aura Balloon Decoration', 'Dreamy Moments Decoration'),
    ('Aura Balloon', 'Dreamy Moments'),
]

for f in files:
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    new_content = content
    for old, new in replacements:
        new_content = new_content.replace(old, new)
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(new_content)
        print('Updated:', os.path.basename(f))

print('Done.')
