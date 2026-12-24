from pathlib import Path

import polib


BASE_DIR = Path(__file__).resolve().parent

# Find all translation files
# Находим все файлы переводов
for po_file in (BASE_DIR / 'locale').rglob('*.po'):
    translations = polib.pofile(str(po_file))
    mo_file = po_file.with_suffix('.mo')

    # Compile translations into MO files
    # Компилируем переводы в файлы MO
    translations.save_as_mofile(str(mo_file))

    print(f'Compiled: {mo_file.relative_to(BASE_DIR)}')

print('Translations compiled successfully!')