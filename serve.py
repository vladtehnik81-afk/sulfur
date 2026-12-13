"""Run python serve.py and open http://localhost:3000/"""
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import argparse, os

class Site(SimpleHTTPRequestHandler):
    def translate_path(self,path):
        if urlsplit(path).path.startswith('/sulfur/'):
            return str(Path.cwd()/'index.html')
        return super().translate_path(path)

if __name__=='__main__':
    os.chdir(Path(__file__).resolve().parent)
    args=argparse.ArgumentParser()
    args.add_argument('--bind',default='127.0.0.1')
    args.add_argument('--port',default=3000,type=int)
    cfg=args.parse_args()
    print(f'http://localhost:{cfg.port}/',flush=True)
    ThreadingHTTPServer((cfg.bind,cfg.port),Site).serve_forever()
