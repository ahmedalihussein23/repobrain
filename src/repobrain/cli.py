import argparse,json
from pathlib import Path
from .core import index_repository,search

def main():
 p=argparse.ArgumentParser(prog='repobrain',description='Index Python symbols and imports without executing repository code.')
 s=p.add_subparsers(dest='cmd',required=True); i=s.add_parser('index'); i.add_argument('root'); i.add_argument('-o','--output',default='repobrain-index.json')
 q=s.add_parser('search'); q.add_argument('index'); q.add_argument('query')
 a=p.parse_args()
 if a.cmd=='index':
  data=index_repository(a.root); Path(a.output).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8'); print(json.dumps({'files':data['python_files'],'output':a.output}))
 else: print(json.dumps(search(json.loads(Path(a.index).read_text(encoding='utf-8')),a.query),indent=2))
if __name__=='__main__': main()
