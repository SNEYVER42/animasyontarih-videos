# "<gün> <ay> HH:MM planlı" zamanı geçmişse -> "paylaşıldı <gün> <ay>" (TR saati)
import re, datetime as d
AY = {'Oca':1,'Şub':2,'Mar':3,'Nis':4,'May':5,'Haz':6,'Tem':7,'Ağu':8,'Eyl':9,'Eki':10,'Kas':11,'Ara':12}
now = d.datetime.utcnow() + d.timedelta(hours=3)
rx = re.compile(r'(\d{1,2}) (\w{3}) (\d{1,2}):(\d{2}) planlı[^,\n]*')
def fix(m):
    g, a, h, mi = int(m[1]), AY.get(m[2]), int(m[3]), int(m[4])
    if not a: return m[0]
    y = now.year if a >= now.month - 6 else now.year + 1
    if a == 12 and now.month == 1: y = now.year - 1
    return f'paylaşıldı {g} {m[2]}' if d.datetime(y, a, g, h, mi) + d.timedelta(minutes=30) < now else m[0]
for p in ('paylasim/plan.csv',):
    t = open(p, encoding='utf-8').read(); n = rx.sub(fix, t)
    if n != t: open(p, 'w', encoding='utf-8').write(n); print('updated', p)
