import os, glob

folder = r'c:\Users\Admin\Downloads\balloon aura'
files = glob.glob(os.path.join(folder, '*.html'))

# Old A-letter paths
old_a = '''    <!-- Crisp Bright 'A' Loop Connected to Hot Air Balloon -->
    <path d="M46 28L25 76C21 85 11 84 12 75C13 66 30 61 52 54L62 50" stroke="url(#auraLineBright)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M46 28L66 76C70 84 61 87 57 79L44 52" stroke="url(#auraLineBright)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'''

# New D-letter paths (clean D shape with balloon attached)
new_d = '''    <!-- Crisp Bright 'D' Letter Connected to Hot Air Balloon -->
    <path d="M22 22L22 78" stroke="url(#auraLineBright)" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M22 22C22 22 50 18 58 32C66 46 66 54 58 68C50 82 22 78 22 78" stroke="url(#auraLineBright)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <path d="M22 50L42 50" stroke="url(#auraLineBright)" stroke-width="2.5" stroke-linecap="round"/>'''

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    if old_a in content:
        new_content = content.replace(old_a, new_d)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(new_content)
        print('Updated:', os.path.basename(f))
        count += 1

print(f'Total files updated: {count}')
