import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

xml_path = sys.argv[1]
for outer in range(6):
    found = False
    for attempt in range(5):
        subprocess.run(['adb', 'shell', 'uiautomator', 'dump', '/sdcard/window.xml'], check=False)
        subprocess.run(['adb', 'pull', '/sdcard/window.xml', xml_path], check=False)
        try:
            tree = ET.parse(xml_path)
        except Exception:
            time.sleep(2)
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
                    found = True
                    break
        if found:
            break
        time.sleep(1)
    if not found:
        print('JUST ONCE not visible, assuming chooser closed')
        sys.exit(0)
    time.sleep(3)
print('chooser still visible after retries')
sys.exit(1)
