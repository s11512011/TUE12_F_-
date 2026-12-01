from pathlib import Path
from threading import Lock
import random
import uuid

from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False

NAMES = [
    '兔子', '吃魚兔', '小雞', '青蛙', '絲襪兔', '老鼠', '羊', '長頸鹿',
    '狗', '魚', '內褲兔', '企鵝', '讚兔', '驚訝兔', '鳥', '再翻一次', '休息一回合'
]
games = {}
lock = Lock()


def new_game(n):
    deck = list(range(17)) * 2
    random.shuffle(deck)
    return dict(
        deck=deck, scores=[0] * n, current=0, turn=1, removed=set(),
        opened=[], pending=[], phase='play',
        message='請翻開第一張卡牌', special=None
    )


def view(g):
    return dict(
        scores=g['scores'],
        current=g['current'],
        turn=g['turn'],
        phase=g['phase'],
        message=g['message'],
        special=g['special'],
        cards=[
            dict(
                status='removed' if i in g['removed'] else
                       'open' if i in g['opened'] else 'hidden',
                face=c if i in g['opened'] else None
            )
            for i, c in enumerate(g['deck'])
        ],
        winners=[
            i + 1 for i, score in enumerate(g['scores'])
            if score == max(g['scores'])
        ] if g['phase'] == 'finished' else []
    )


def flip(g, i):
    if (g['phase'] != 'play' or type(i) is not int or not 0 <= i < len(g['deck'])
            or i in g['removed'] or i in g['opened']):
        raise ValueError('目前不能翻這張牌')

    card = g['deck'][i]
    g['opened'].append(i)

    if card >= 15:
        g['pending'] = [i]
        g['special'] = card
        g['phase'] = 'extra' if card == 15 else 'end'
        g['message'] = (
            '再翻一次！保留原本動物卡，請補翻一張。'
            if card == 15 else
            '休息一回合！目前回合結束，換下一位玩家。'
        )
    elif len(g['opened']) == 2:
        a, b = g['opened']
        g['phase'] = 'end'
        if g['deck'][a] == g['deck'][b]:
            g['scores'][g['current']] += 2
            g['pending'] = [a, b]
            g['message'] = '配對成功！獲得 2 分。'
        else:
            g['message'] = '配對失敗！兩張卡將蓋回。'
    else:
        g['message'] = '請翻開第二張動物卡'


def advance(g):
    if g['phase'] not in ('extra', 'end'):
        raise ValueError('目前不能繼續')

    g['removed'].update(g['pending'])
    g['opened'] = [i for i in g['opened'] if i not in g['removed']]
    g['pending'] = []
    g['special'] = None

    if g['phase'] == 'extra':
        g['phase'] = 'play'
        g['message'] = '請補翻一張動物卡'
        return

    g['opened'] = []
    if sum(g['scores']) == 30:
        g['phase'] = 'finished'
        g['message'] = '所有動物卡配對完成！'
        return

    g['current'] = (g['current'] + 1) % len(g['scores'])
    g['turn'] += 1
    g['phase'] = 'play'
    g['message'] = '請翻開第一張卡牌'


@app.get('/')
def index():
    return send_from_directory(ROOT, 'index.html')


@app.get('/<path:filename>')
def project_file(filename):
    # Only serve files contained in the project directory.
    return send_from_directory(ROOT, filename)


@app.post('/api/start')
@app.post('/api/flip')
@app.post('/api/advance')
def game_api():
    try:
        data = request.get_json(force=True) or {}
        with lock:
            if request.path == '/api/start':
                players = data.get('players')
                if type(players) is not int or players not in (2, 3):
                    raise ValueError('玩家人數必須是 2 或 3')
                token = uuid.uuid4().hex
                games[token] = new_game(players)
            else:
                token = data['id']
                game = games[token]
                if request.path == '/api/flip':
                    flip(game, data['index'])
                elif request.path == '/api/advance':
                    advance(game)

            result = dict(id=token, **view(games[token]))
        return jsonify(result)
    except (ValueError, KeyError, TypeError):
        return jsonify({'error': '操作無效，請重試或重新開始。'}), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
