#!/usr/bin/env python3
"""Daily newsletter builder. Edit ONLY the content fields in dict v (and the plain-text replacements) for today, then run:
   python3 make_daily.py   -> writes /mnt/user-data/outputs/newsletter-<DATE>.html/.txt/-subject.txt/.png
Needs: npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono in /tmp/sc (done below if missing).
Repo path: /home/claude/wall-street-awards. DATE_TAG below must be today's YYYY-MM-DD."""
import os,subprocess
DATE_TAG='2026-11-30'
if not os.path.exists('/tmp/sc/node_modules/@fontsource'):
    os.makedirs('/tmp/sc',exist_ok=True)
    subprocess.run('cd /tmp/sc && npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono >/dev/null 2>&1',shell=True)
os.makedirs('/tmp/nl',exist_ok=True)
SHOT="const {chromium}=require('/tmp/sc/node_modules/playwright');\n(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--no-sandbox']});\nconst p=await b.newPage({viewport:{width:600,height:900},deviceScaleFactor:2});\nawait p.goto('file:///tmp/nl/render.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);\nawait p.screenshot({path:'/mnt/user-data/outputs/newsletter-2026-11-25.png',fullPage:true});await b.close();})();\n"
open('/tmp/nl/shot.js','w').write(SHOT.replace('newsletter-2026-11-25',"newsletter-'+DATE_TAG+'") if False else SHOT)
import re
src=open('/home/claude/wall-street-awards/newsletter/build.py').read()
src=src.split('def fontcss')[0]
exec(src)
import base64
G=f'<span style="color:{GOLD};">'
d='/tmp/sc/node_modules/@fontsource/'
def f(fam,path,w):
    b=base64.b64encode(open(d+path,'rb').read()).decode()
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2');}}"
fonts='<style>'+f('Archivo Black','archivo-black/files/archivo-black-latin-400-normal.woff2',400)+f('Outfit','outfit/files/outfit-latin-400-normal.woff2',400)+f('Outfit','outfit/files/outfit-latin-700-normal.woff2',700)+f('JetBrains Mono','jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2',400)+f('JetBrains Mono','jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2',700)+'</style>'
v={'SUBJ':'Stock futures rise after the best week since April 2025','PRE':'Tech rebound, Huang testimony and the jobs report headline the week.','DATE':'MON NOV 30, 2026','ALT':'Stock futures rise after the best week since April 2025',
'HEADLINE':f'Stock futures {G}rise</span> after the S&amp;P 500\'s best week since April 2025.',
'NEWS':'Stock futures were higher before the open today, per Yahoo Finance and MT Newswires. S&P 500 futures were up about 0.6% and Nasdaq futures about 1.1% to 1.2%, per the same reports. That follows Friday\'s half-day session, when the S&P 500 rose 1.60%, the Nasdaq rose 2.31% and the Dow rose 1.18%, per Yahoo Finance and CNBC via Liputan6. The S&P 500 finished its best week since April 2025, per Yahoo Finance and Bloomberg. Futures are an early signal, not the open.',
'T1':('DOW FRI','+1.18%',GREEN),'T2':('S&amp;P 500 FRI','+1.60%',GREEN),'T3':('NASDAQ FRI','+2.31%',GREEN),
'NUMNOTE':'Friday closing figures, per Yahoo Finance and CNBC (via Liputan6). Futures moves are premarket and can change by the bell.',
'BUL':['Watch the calendar. Nvidia CEO Jensen Huang is set to face Congress this week, with a Senate hearing on Thursday, per Benzinga and Yahoo Finance. Headlines from those hearings may move AI stocks.','Watch Friday at 8:30 AM ET. The November jobs report is the last major input before the Fed\'s December meeting, per Morningstar and Benzinga. Rate hopes can move fast on that number.'],
'QA':[('Do futures mean stocks will rise today?','No. Futures trade before the market opens, so they show early mood, not the result. They can reverse by the bell, per Yahoo Finance.')],
'MIDBTN':'BOOK A CALL','NOTE':'Sniper, here is how I see it. Futures are pointing up after the S&P 500\'s best week since April 2025, per Yahoo Finance and Bloomberg. But a bounce is not a trend. The same week started with an AI sell-off, per Yahoo Finance. Rates matter here. Traders see a December Fed hike as very likely, per Benzinga, and higher rates can pressure tech first. That is why Friday\'s jobs number may matter more than a green premarket. I do not chase the first candle. I wait for the data, then I watch the reaction. Emotions run the tape after a big week. Problem solvers do not panic. They pivot. Hit reply and tell me what you are watching.',
'CTATEXT':'Join our community and learn how to profit from the news. Book a call to get started.','TRUST':'2,000+ students have learned with us. On the call, we show you your next step.','CTABTN':'BOOK A CALL','CTAURL':'https://www.optionssnipersuniversity.com/book-call-now','PS':'Not sure where to start? We will point you to your next step.','PSLINK':'Book your call here.','SRC':'Yahoo Finance, MT Newswires, Benzinga, Morningstar and CNBC (via Liputan6)'}
logo='https://raw.githubusercontent.com/optionssnipers/wall-street-awards/main/newsletter/osu-logo.png'
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.html','w').write(page(v,logo,'',fonts='',ICON=''))
open('/tmp/nl/render.html','w').write(page(v,'/home/claude/wall-street-awards/newsletter/osu-logo.png','',fonts=fonts,ICON=''))
t=open('/home/claude/wall-street-awards/newsletter/email-plain-text.txt').read()
rep={'[[DATE]]':v['DATE'],'[[HEADLINE]]':re.sub('<[^>]+>','',v['HEADLINE']).replace('&amp;','&'),
'[[One sentence per line.]]':v['NEWS'].replace('. ','.\n'),
'[[T1_NAME]] [[T1_MOVE]]':'DOW FRI +1.18%','[[T2_NAME]] [[T2_MOVE]]':'S&P 500 FRI +1.60%','[[T3_NAME]] [[T3_MOVE]]':'NASDAQ FRI +2.31%',
'[[MONEY_IDEA_1: level or event to watch, with a number]]':v['BUL'][0],'[[MONEY_IDEA_2: how a trader plays it]]':v['BUL'][1],
'[[Q1]]':v['QA'][0][0],'[[A1]]':v['QA'][0][1],'[[WASI NOTE]] Hit reply and tell me what you are watching.':v['NOTE'],
'[[BOOKING_LINK]]':v['CTAURL'],'[[SOURCES]]':v['SRC']}
for k,x in rep.items(): t=t.replace(k,x)
t=t.replace('- Know the risk. Options can lose all the money you put in. Only use money you can afford to lose.\n','')
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.txt','w').write(t)
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}-subject.txt','w').write('SUBJECT: '+v['SUBJ']+'\nPREHEADER: '+v['PRE']+'\n')
print(re.findall(r'\[\[.*?\]\]',t))

shot=open('/tmp/nl/shot.js').read().replace('newsletter-2026-11-25.png','newsletter-%s.png'%DATE_TAG)
open('/tmp/nl/shot.js','w').write(shot)
subprocess.run(['node','/tmp/nl/shot.js'],check=True)
print('done',DATE_TAG)
