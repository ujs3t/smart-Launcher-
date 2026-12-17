#!/usr/bin/env python3
"""Inject a minimal Android AppWidget into an Apktool-decoded APK."""
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1])
source = Path(__file__).resolve().parent
manifest = root / 'AndroidManifest.xml'
text = manifest.read_text(encoding='utf-8')
if text.count('</application>') != 1 or 'smartliquidglass.SampleWidget' in text:
    raise SystemExit('Unexpected manifest or already injected')
receiver = '''        <receiver android:name="smartliquidglass.SampleWidget" android:label="@string/slg_widget_label" android:exported="true">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE"/>
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/slg_sample_widget_info"/>
        </receiver>
    '''
text = text.replace('</application>', receiver + '</application>')
manifest.write_text(text, encoding='utf-8')
for item in (source / 'res').rglob('*'):
    if item.is_file():
        target = root / 'res' / item.relative_to(source / 'res')
        if target.exists():
            raise SystemExit(f'Resource collision: {target}')
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(item, target)
# A separate dex avoids disturbing existing dex files.
target = root / 'smali_classes4' / 'smartliquidglass' / 'SampleWidget.smali'
if target.exists():
    raise SystemExit('Smali collision')
target.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source / 'smali/smartliquidglass/SampleWidget.smali', target)
print('Injected one static sample AppWidget; no original code modified.')
