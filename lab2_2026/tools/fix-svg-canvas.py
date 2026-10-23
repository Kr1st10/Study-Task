"""PlantUML/smetana can place a use-case boundary above SVG viewBox."""
from pathlib import Path
import re
p=Path(__file__).resolve().parent.parent/'diagrams/02_use_cases.svg'
s=p.read_text()
# Keep all original vector geometry; extend the viewport to include its boundary.
if 'viewBox="0 0 ' in s:
    w,h=map(int,re.search(r'viewBox="0 0 (\d+) (\d+)"',s).groups())
    s=s.replace(f'viewBox="0 0 {w} {h}"',f'viewBox="0 -40 {w} {h+40}"',1)
    s=s.replace(f'height="{h}px"',f'height="{h+40}px"',1)
    s=s.replace(f'height:{h}px',f'height:{h+40}px',1)
    p.write_text(s)
