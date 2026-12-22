import glob, os

folder = r'c:\Users\Admin\Downloads\balloon aura'
files = glob.glob(os.path.join(folder, '*.html'))

# Old A paths in favicon (URL-encoded)
old_a = "M44 26L21 78C17 87 7 86 8 76C9 67 27 61 50 54L61 50' stroke='%23FFFFFF' stroke-width='6' stroke-linecap='round' fill='none'/%3E%3Cpath d='M44 26L65 78C69 86 60 89 56 80L42 52' stroke='%23FFFFFF' stroke-width='6' stroke-linecap='round' fill='none'"

# New D paths in favicon (URL-encoded)
new_d = "M18 20L18 80' stroke='%23FFFFFF' stroke-width='7' stroke-linecap='round'/%3E%3Cpath d='M18 20C18 20 48 16 56 32C64 48 64 52 56 68C48 84 18 80 18 80' stroke='%23FFFFFF' stroke-width='6' stroke-linecap='round' fill='none'/%3E%3Cpath d='M18 50L38 50' stroke='%23FFFFFF' stroke-width='4' stroke-linecap='round' fill='none'"

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    if old_a in content:
        new_content = content.replace(old_a, new_d)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(new_content)
        print('Updated favicon in:', os.path.basename(f))
        count += 1

# Also print what the favicon line looks like in index.html for debug
with open(os.path.join(folder, 'index.html'), 'r', encoding='utf-8') as fh:
    c = fh.read()
i = c.find('link rel=')
print('\nFavicon line preview:')
print(c[i:i+300])
print(f'\nTotal updated: {count}')
