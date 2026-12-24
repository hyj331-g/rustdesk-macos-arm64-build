import plistlib
import sys
from pathlib import Path


bundle = Path(sys.argv[1])
with (bundle / 'Contents/Info.plist').open('rb') as handle:
    info = plistlib.load(handle)

expected = {
    'CFBundleDisplayName': 'Stitch',
    'CFBundleName': 'Stitch',
    'CFBundleExecutable': 'Stitch',
    'CFBundleIdentifier': 'com.carriez.stitch',
}
errors = [f'{key}: expected {value!r}, got {info.get(key)!r}'
          for key, value in expected.items() if info.get(key) != value]
schemes = [scheme for entry in info.get('CFBundleURLTypes', [])
           for scheme in entry.get('CFBundleURLSchemes', [])]
if schemes != ['stitch']:
    errors.append(f'Expected only the stitch URL scheme, got {schemes!r}')
if bundle.name != 'Stitch.app':
    errors.append(f'Expected Stitch.app, got {bundle.name}')
if not (bundle / 'Contents/MacOS/Stitch').is_file():
    errors.append('Stitch executable is missing')
if (bundle / 'Contents/MacOS/RustDesk').exists():
    errors.append('The old RustDesk executable remains')
if errors:
    sys.exit('\n'.join(errors))
print('Stitch bundle identity and URL registration verified')
