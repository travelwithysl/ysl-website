# The 2027 holiday planner calendar in the journal story `holiday-planner-2027` (articles.py, articles_zh.py).
# Each break: first day, number of days, holiday and destination, in English and Chinese.
# Holidays are for Selangor and Kuala Lumpur, from public calendars; destinations match real departures in GD_DATES.
import datetime as D

def _d(m, d, y=2027):
    return D.date(y, m, d)

HOLIDAYS = {_d(1, 22), _d(2, 6), _d(2, 7), _d(2, 8), _d(3, 10), _d(3, 11), _d(5, 17), _d(5, 20), _d(6, 6), _d(6, 7),
            _d(8, 31), _d(9, 16), _d(10, 28), _d(12, 25), _d(1, 1, 2028)}
BREAKS = [
    (_d(1, 22), 3, 'Thaipusam', 'Penang or Ipoh', '大宝森节', '槟城、怡保'),
    (_d(2, 6), 9, 'Chinese New Year', 'Lapland, Türkiye or Bali', '农历新年', '拉普兰、土耳其、巴厘岛'),
    (_d(3, 6), 9, 'Hari Raya Aidilfitri', 'Türkiye, Korea or Bali', '开斋节', '土耳其、韩国、巴厘岛'),
    (_d(5, 15), 9, 'Hari Raya Haji and Wesak', 'Sydney or Zhangjiajie', '哈芝节与卫塞节', '悉尼、张家界'),
    (_d(6, 3), 5, 'Agong’s Birthday', 'Da Nang or Taipei', '国家元首诞辰', '岘港、台北'),
    (_d(8, 28), 4, 'Merdeka', 'Langkawi or Kota Kinabalu', '国庆日', '浮罗交怡、亚庇'),
    (_d(9, 16), 4, 'Malaysia Day', 'Cameron Highlands', '马来西亚日', '金马伦高原'),
    (_d(10, 26), 6, 'Deepavali', 'Korea in autumn', '屠妖节', '韩国赏秋'),
    (_d(12, 25), 9, 'Christmas and New Year', 'Harbin in the snow', '圣诞与元旦', '哈尔滨看雪'),
]
_EN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
_ZH = '一二三四五六日'
_MON = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

def calendar(zh=False):
    key = ('请假', '周末', '公共假期') if zh else ('Take leave', 'Weekend', 'Public holiday')
    out = '<div class="lv-key">' + ''.join(f'<span><i class="{c}"></i>{k}</span>' for c, k in zip('lwh', key)) + '</div>\n    <ol class="lv">'
    for start, n, en, en_go, cn, cn_go in BREAKS:
        cells, leave = '', 0
        for i in range(n):
            x = start + D.timedelta(i)
            c = 'h' if x in HOLIDAYS else 'w' if x.weekday() > 4 else 'l'
            leave += c == 'l'
            cells += f'<span class="{c}"><small>{_ZH[x.weekday()] if zh else _EN[x.weekday()]}</small>{x.day}</span>'
        if zh:
            note = f'请{leave}天，连休{n}天' if leave else f'不用请假，连休{n}天'
        else:
            note = f'{leave} day{"s" if leave > 1 else ""} of leave, {n} days off' if leave else f'No leave, {n} days off'
        month = f'{start.month}月' if zh else _MON[start.month]
        out += (f'<li><div class="lv-t"><span class="lv-m">{month}</span><b>{cn if zh else en}</b><em>{note}</em>'
                f'<span class="lv-go">{cn_go if zh else en_go}</span></div><div class="lv-d">{cells}</div></li>')
    return out + '</ol>'
