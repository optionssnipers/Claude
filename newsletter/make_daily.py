#!/usr/bin/env python3
"""Daily newsletter builder. Edit ONLY the content fields in dict v (and the plain-text replacements) for today, then run:
   python3 make_daily.py   -> writes /mnt/user-data/outputs/newsletter-<DATE>.html/.txt/-subject.txt/.png
Needs: npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono in /tmp/sc (done below if missing).
Repo path: /home/claude/wall-street-awards. DATE_TAG below must be today's YYYY-MM-DD."""
import os,subprocess
DATE_TAG='2026-12-01'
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
v={'SUBJ':'Futures edge higher as Huang heads to Washington','PRE':'Nvidia CEO in Washington, ISM and JOLTS data, and Friday\'s jobs report.','DATE':'TUE DEC 1, 2026','ALT':'Futures edge higher as Huang heads to Washington',
'HEADLINE':f'Stock futures {G}edge higher</span> as Nvidia\'s Huang heads to Washington.',
'NEWS':'Stock futures were slightly higher before the open today, per Yahoo Finance and TipRanks. S&amp;P 500 futures were up about 0.3%, per both reports. Dow futures were up about 0.1% to 0.2%, per TipRanks and Yahoo Finance. That follows Monday, when the Nasdaq rose about 1.5% and the S&amp;P 500 rose about 0.6%, per Yahoo Finance. Yahoo Finance said the S&amp;P 500 and Nasdaq posted their worst November since 2008. Futures are an early signal, not the open.',
'T1':('DOW MON','+0.10%',GREEN),'T2':('S&amp;P 500 MON','+0.6%',GREEN),'T3':('NASDAQ MON','+1.5%',GREEN),
'NUMNOTE':'Monday closing moves, per Yahoo Finance. Nasdaq also +1.45%, per TipRanks. S&amp;P 500 is approximate. Futures moves are premarket and can change by the bell.',
'BUL':['Watch today\'s data. ISM manufacturing and JOLTS job openings are due this morning, per Yahoo Finance. Nvidia CEO Jensen Huang is set for a closed-door House hearing today and a public hearing Thursday, per Yahoo Finance.','Watch Friday\'s jobs report. Markets priced a high chance of a Fed rate hike on December 9, per Bloomberg via TipRanks. Strong data can move rate bets fast.'],
'QA':[('Do futures mean stocks will rise today?','No. Futures trade before the market opens, so they show early mood, not the result. They can reverse by the bell, per Yahoo Finance.')],
'MIDBTN':'BOOK A CALL','NOTE':'Sniper, here is how I see it. Futures are edging up after a strong Monday for tech, per Yahoo Finance. But the month before it was rough. Yahoo Finance said the S&P 500 and Nasdaq had their worst November since 2008. One green day does not erase that. Today the tape has two catalysts. ISM and JOLTS data can shift rate bets. Huang\'s Washington visit can move AI names on headlines. Markets priced a high chance of a Fed hike on December 9, per Bloomberg via TipRanks, and rates can pressure growth stocks. I do not chase a bounce. I wait for the data, then I watch the reaction. Emotions run the tape after a bad month. Problem solvers do not panic. They pivot. Hit reply and tell me what you are watching.',
'CTATEXT':'Join our community and learn how to profit from the news. Book a call to get started.','TRUST':'2,000+ students have learned with us. On the call, we show you your next step.','CTABTN':'BOOK A CALL','CTAURL':'https://www.optionssnipersuniversity.com/book-call-now','PS':'Not sure where to start? We will point you to your next step.','PSLINK':'Book your call here.','SRC':'Yahoo Finance, TipRanks (citing Bloomberg) and Seeking Alpha'}
logo='https://raw.githubusercontent.com/optionssnipers/wall-street-awards/main/newsletter/osu-logo.png'
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.html','w').write(page(v,logo,'',fonts='',ICON=''))
open('/tmp/nl/render.html','w').write(page(v,'/home/claude/wall-street-awards/newsletter/osu-logo.png','',fonts=fonts,ICON=''))
t=open('/home/claude/wall-street-awards/newsletter/email-plain-text.txt').read()
rep={'[[DATE]]':v['DATE'],'[[HEADLINE]]':re.sub('<[^>]+>','',v['HEADLINE']).replace('&amp;','&'),
'[[One sentence per line.]]':v['NEWS'].replace('. ','.\n'),
'[[T1_NAME]] [[T1_MOVE]]':'DOW MON +0.10%','[[T2_NAME]] [[T2_MOVE]]':'S&P 500 MON +0.6%','[[T3_NAME]] [[T3_MOVE]]':'NASDAQ MON +1.5%',
'[[MONEY_IDEA_1: level or event to watch, with a number]]':v['BUL'][0],'[[MONEY_IDEA_2: how a trader plays it]]':v['BUL'][1],
'[[Q1]]':v['QA'][0][0],'[[A1]]':v['QA'][0][1],'[[WASI NOTE]] Hit reply and tell me what you are watching.':v['NOTE'],
'[[BOOKING_LINK]]':v['CTAURL'],'[[SOURCES]]':v['SRC']}
for k,x in rep.items(): t=t.replace(k,x)
t=t.replace('&amp;','&')
t=t.replace('- Know the risk. Options can lose all the money you put in. Only use money you can afford to lose.\n','')
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.txt','w').write(t)
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}-subject.txt','w').write('SUBJECT: '+v['SUBJ']+'\nPREHEADER: '+v['PRE']+'\n')
print(re.findall(r'\[\[.*?\]\]',t))

shot=open('/tmp/nl/shot.js').read().replace('newsletter-2026-11-25.png','newsletter-%s.png'%DATE_TAG)
open('/tmp/nl/shot.js','w').write(shot)
subprocess.run(['node','/tmp/nl/shot.js'],check=True)
print('done',DATE_TAG)
