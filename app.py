from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
import json, random, uuid

ROOT = Path(__file__).resolve().parent
NAMES = ['兔子','吃魚兔','小雞','青蛙','絲襪兔','老鼠','羊','長頸鹿','狗','魚','內褲兔','企鵝','讚兔','驚訝兔','鳥','再翻一次','休息一回合']
games = {}
lock = Lock()

def new_game(n):
    deck = list(range(17))*2
    random.shuffle(deck)
    return dict(deck=deck, scores=[0]*n, current=0, turn=1, removed=set(), opened=[], pending=[], phase='play', message='請翻開第一張卡牌', special=None)

def view(g):
    return dict(scores=g['scores'], current=g['current'], turn=g['turn'], phase=g['phase'], message=g['message'], special=g['special'], cards=[dict(status='removed' if i in g['removed'] else 'open' if i in g['opened'] else 'hidden', face=c if i in g['opened'] else None) for i,c in enumerate(g['deck'])], winners=[i+1 for i,s in enumerate(g['scores']) if s==max(g['scores'])] if g['phase']=='finished' else [])

def flip(g,i):
    if g['phase']!='play' or type(i)!=int or not 0<=i<34 or i in g['removed'] or i in g['opened']: raise ValueError('目前不能翻這張牌')
    c=g['deck'][i]; g['opened'].append(i)
    if c>=15:
        g['pending']=[i]; g['special']=c; g['phase']='extra' if c==15 else 'end'
        g['message']='再翻一次！保留原本動物卡，請補翻一張。' if c==15 else '休息一回合！目前回合結束，換下一位玩家。'
    elif len(g['opened'])==2:
        a,b=g['opened']; g['phase']='end'
        if g['deck'][a]==g['deck'][b]:
            g['scores'][g['current']]+=2; g['pending']=[a,b]; g['message']='配對成功！獲得 2 分。'
        else: g['message']='配對失敗！兩張卡將蓋回。'
    else: g['message']='請翻開第二張動物卡'

def advance(g):
    if g['phase'] not in ('extra','end'): raise ValueError('目前不能繼續')
    g['removed'].update(g['pending']); g['opened']=[i for i in g['opened'] if i not in g['removed']]; g['pending']=[]; g['special']=None
    if g['phase']=='extra':
        g['phase']='play'; g['message']='請補翻一張動物卡'; return
    g['opened']=[]
    if sum(g['scores'])==30:
        g['phase']='finished'; g['message']='所有動物卡配對完成！'; return
    g['current']=(g['current']+1)%len(g['scores']); g['turn']+=1; g['phase']='play'; g['message']='請翻開第一張卡牌'

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def do_POST(self):
        try:
            data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))))
            with lock:
                if self.path=='/api/start':
                    n=data['players']; assert n in (2,3); token=uuid.uuid4().hex; games[token]=new_game(n)
                else:
                    token=data['id']; g=games[token]
                    if self.path=='/api/flip': flip(g,data['index'])
                    elif self.path=='/api/advance': advance(g)
                    else: raise ValueError('未知操作')
                result=dict(id=token, **view(games[token])); status=200
        except (ValueError,KeyError,AssertionError,TypeError): result={'error':'操作無效，請重試或重新開始。'}; status=400
        raw=json.dumps(result,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)

if __name__=='__main__':
    print('Open http://127.0.0.1:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
