import os
import re
from html.parser import HTMLParser
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from behave import given, then, when

BANGTSI = os.getenv('HIANSI_IP_URL', 'http://localhost:8080')


class 網頁(HTMLParser):

    def __init__(self, html):
        super().__init__()
        self.標籤陣 = []
        self.文字 = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == 'meta':
            return
        self.標籤陣.append((tag, dict(attrs).get('id')))

    def handle_endtag(self, tag):
        self.標籤陣.pop()

    def handle_data(self, data):
        for tag, id_ in self.標籤陣:
            self.文字[tag] = self.文字.get(tag, '') + data
            if id_:
                self.文字['#' + id_] = self.文字.get('#' + id_, '') + data


def 開網頁(context, 路徑):
    headers = {}
    if hasattr(context, 'xff'):
        headers['X-Forwarded-For'] = context.xff
    try:
        回應 = urlopen(Request(BANGTSI + 路徑, headers=headers), timeout=10)
    except HTTPError as 錯誤:
        回應 = 錯誤
    with 回應:
        context.狀態碼 = 回應.status
        context.headers = 回應.headers
        context.html = 回應.read().decode('utf-8')


def 光度(色水):
    光 = 0
    for 位置, 比重 in ((1, 0.2126), (3, 0.7152), (5, 0.0722)):
        值 = int(色水[位置:位置 + 2], 16) / 255
        if 值 <= 0.04045:
            值 = 值 / 12.92
        else:
            值 = ((值 + 0.055) / 1.055) ** 2.4
        光 += 比重 * 值
    return 光


def 對比(字, 底):
    暗, 光 = sorted((光度(字), 光度(底)))
    return (光 + 0.05) / (暗 + 0.05)


@given('nginx-proxy 傳來ê X-Forwarded-For 是 "{xff}"')
def step_xff(context, xff):
    context.xff = xff


@when('使用者開頭頁')
def step_khui_thauiah(context):
    開網頁(context, '/')
    assert context.狀態碼 == 200, context.狀態碼


@when('使用者開 "{路徑}"')
def step_khui(context, 路徑):
    開網頁(context, 路徑)


@then('標題是 "{標題}"')
def step_piautue(context, 標題):
    頁 = 網頁(context.html)
    assert 頁.文字['title'] == 標題, 頁.文字['title']
    assert 頁.文字['h1'] == 標題, 頁.文字['h1']


@then('內容是 "{內容}"')
def step_lueiong(context, 內容):
    頁 = 網頁(context.html)
    assert 頁.文字['p'].strip() == 內容, 頁.文字['p']


@then('Cache-Control 是 "{值}"')
def step_cache(context, 值):
    assert context.headers['Cache-Control'] == 值, context.headers


@then('robots 設定是 "{值}"')
def step_robots(context, 值):
    assert f'<meta name="robots" content="{值}">' in context.html


@then('有 "{字}" button')
def step_button(context, 字):
    頁 = 網頁(context.html)
    assert 頁.文字['button'] == 字, 頁.文字['button']


@then('button 欲複製ê內容是 "{內容}"')
def step_copy(context, 內容):
    assert 'writeText(ip.textContent)' in context.html
    頁 = 網頁(context.html)
    assert 頁.文字['#ip'] == 內容, 頁.文字['#ip']


@then('HTTP 狀態碼是 {狀態碼:d}')
def step_status(context, 狀態碼):
    assert context.狀態碼 == 狀態碼, context.狀態碼


@then('{模式}模式 "{字}" khǹg tī "{底}" 頂懸，對比上少 {上少:g}')
def step_tuipi(context, 模式, 字, 底, 上少):
    root陣 = re.findall(r':root\s*{([^}]*)}', context.html)
    色水 = dict(re.findall(
        r'--([\w-]+):\s*(#[0-9a-f]{6});',
        root陣[('淺色', '深色').index(模式)],
    ))
    結果 = 對比(色水[字], 色水[底])
    assert 結果 >= 上少, f'{色水[字]} / {色水[底]} = {結果:.2f}'
