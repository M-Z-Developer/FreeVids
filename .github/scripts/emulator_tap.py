import re
import subprocess
import sys
import xml.etree.ElementTree as ET

xml_path = sys.argv[1]
for attempt in range(10):
    subprocess.run(['adb', 'shell', 'uiautomator', 'dump', '/sdcard/window.xml'], check=False)
    subprocess.run(['adb', 'pull', '/sdcard/window.xml', xml_path], check=False)
    try:
        tree = ET.parse(xml_path)
    except Exception:
        continue
    for node in tree.iter('node'):
        text = (node.get('text') or '').strip()
        desc = (node.get('content-desc') or '').strip()
        if text.upper() == 'JUST ONCE' or desc.upper() == 'JUST ONCE':
            m = re.match(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]', node.get('bounds', ''))
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                subprocess.run(['adb', 'shell', 'input', 'tap', str((x1 + x2) // 2), str((y1 + y2) // 2)], check=False)
                print('tapped JUST ONCE at', (x1 + x2) // 2, (y1 + y2) // 2)
                sys.exit(0)
print('JUST ONCE not found')
sys.exit(1)
