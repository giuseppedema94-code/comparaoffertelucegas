import sys,re,json,inspect
sys.path.insert(0,'scripts')
src=open('scripts/aggiorna.py',encoding='utf-8').read()
print('MAIN',src[src.rfind('def main'):][:2500].replace('\n','\nMAIN '))
import aggiorna as A
from pathlib import Path
import inspect
print('INIT',inspect.signature(A.Archivio.__init__), 'SRC', inspect.getsource(A.Archivio)[:3000].replace('\n','\nSRC '))
