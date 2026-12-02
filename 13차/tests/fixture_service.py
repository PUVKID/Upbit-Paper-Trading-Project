"""Disposable counter, never a market or research worker."""
import json
import os
from pathlib import Path
import time

work=Path.cwd()/'work'/'runtime12'
work.mkdir(parents=True,exist_ok=True)
(work/'service.json').write_text(json.dumps({'pid':os.getpid()}))
(work/'service.lock').write_text(str(os.getpid()))
counter=0
try:
    while not (work/'STOP').exists():
        counter+=1
        (work/'counter.txt').write_text(str(counter))
        time.sleep(.1)
finally:
    (work/'service.lock').unlink(missing_ok=True)
    (work/'service.json').write_text(json.dumps({'pid':os.getpid(),'state':'stopped'}))
