import sqlite3

def initialize(path):
    with sqlite3.connect(path) as c:
        c.execute('CREATE TABLE IF NOT EXISTS projects(id INTEGER PRIMARY KEY,name TEXT,owner TEXT,due TEXT,progress INTEGER,status TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY,title TEXT,owner TEXT,priority TEXT,status TEXT,created TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY)')
        if not c.execute("SELECT 1 FROM settings WHERE key='seeded'").fetchone():
            c.executemany('INSERT INTO projects(name,owner,due,progress,status) VALUES (?,?,?,?,?)',[('Cloud migration','Infrastructure','2027-01-15',48,'At risk'),('ERP transformation','Applications','2027-02-01',75,'On track'),('Network modernization','Network','2026-12-15',32,'Delayed'),('Security upgrade','Security','2027-01-10',90,'On track')])
            c.executemany('INSERT INTO incidents(title,owner,priority,status,created) VALUES (?,?,?,?,?)',[('VPN outage','Network','Critical','Open','2026-11-30'),('ERP login failure','Applications','High','In progress','2026-11-29'),('Printer issue','Service desk','Low','Resolved','2026-11-28'),('Backup failure','Infrastructure','Critical','Open','2026-11-30')])
            c.execute("INSERT INTO settings VALUES ('seeded')")

def metrics(p,i):
    active=p.status!='Complete'; open_=i.status!='Resolved'
    return {'Active projects':int(active.sum()),'Projects at risk':int(p.status.isin(['At risk','Delayed']).sum()),'Open incidents':int(open_.sum()),'Critical open incidents':int((open_ & (i.priority=='Critical')).sum())}

def briefing(p,i):
    m=metrics(p,i); lines=['## Operational briefing',', '.join(f'{k}: {v}' for k,v in m.items())+'.','### Project risks']
    for r in p[p.status.isin(['At risk','Delayed'])].itertuples(): lines.append(f'- Project #{r.id}: {r.name} — {r.status}, {r.progress}% complete. Review dependencies with {r.owner}.')
    lines.append('### Critical incidents')
    for r in i[(i.status!='Resolved') & (i.priority=='Critical')].itertuples(): lines.append(f'- Incident #{r.id}: {r.title}. Confirm business impact and escalation with {r.owner}.')
    lines.append('### Next action\nReview priorities with accountable owners. No changes have been made automatically.')
    return '\n\n'.join(lines)
