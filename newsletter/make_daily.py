#!/usr/bin/env python3
"""Daily newsletter builder. Edit ONLY the content fields in dict v (and the plain-text replacements) for today, then run:
   python3 make_daily.py   -> writes /mnt/user-data/outputs/newsletter-<DATE>.html/.txt/-subject.txt/.png
Needs: npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono in /tmp/sc (done below if missing).
Repo path: /home/claude/wall-street-awards. DATE_TAG below must be today's YYYY-MM-DD."""
import os,subprocess
DATE_TAG='2026-12-04'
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
v={'SUBJ':'OpenAI report rattles AI stocks','PRE':'Nvidia and Oracle slid premarket, with jobs data due at 8:30 AM ET.','DATE':'FRI DEC 4, 2026','ALT':'OpenAI revenue report hits AI stocks before jobs data',
'HEADLINE':f'OpenAI report {G}hits AI stocks</span> before jobs data.',
'NEWS':'AI stocks slid premarket early today, per Yahoo Finance and 24/7 Wall St. The Wall Street Journal reported late Thursday that OpenAI\'s annualized revenue was about $50 billion at the end of November, per Yahoo Finance and TipRanks. That was nearly 20% below an internal fourth-quarter target, per the report. Nvidia was down more than 3%, per Yahoo Finance and 24/7 Wall St. Oracle was down more than 4%, per 24/7 Wall St and FinanceFeeds. Nasdaq 100 futures were down about 2%, per TipRanks and Yahoo Finance.',
'T1':('NVIDIA PRE','-3%+',RED),'T2':('ORACLE PRE','-4%+',RED),'T3':('NASDAQ FUT','-2%',RED),
'NUMNOTE':'Early premarket readings, per Yahoo Finance, 24/7 Wall St, FinanceFeeds and TipRanks. Near 7 AM ET, Webull quotes showed Nvidia down about 4% and Oracle down about 7%. These can change by the bell.',
'BUL':['Watch the jobs report at 8:30 AM ET. Estimates run from about 86,000 to 90,000 new jobs, with unemployment seen at 4.1%, per TipRanks and Yahoo Finance. Judge the reaction, not just the headline number.','Watch Nvidia and Oracle after the 9:30 AM ET open. See whether the early lows hold or break before you judge the move. A premarket price can change fast.'],
'QA':[('Why is Oracle in the crosshairs?','Oracle has a reported computing deal with OpenAI worth about $300 billion, per TechCrunch and 24/7 Wall St, both citing reporting on the deal. If traders doubt OpenAI\'s growth, they may question that future revenue. The $50 billion figure comes from a news report, and Oracle had not commented, per FinanceFeeds.')],
'MIDBTN':'BOOK A CALL','NOTE':'Sniper, the tape did not wait for the jobs number, because one report about OpenAI hit the AI trade first, per Yahoo Finance and TipRanks. Big spending on chips and cloud rests on the belief that AI revenue keeps climbing. When that belief gets questioned, the suppliers can feel it first. Then 8:30 brings a second force, because jobs data can move rate expectations before the Fed decides next week. I let both hit the tape, then I make my level prove itself. Problem solvers do not panic. They pivot. Hit reply and tell me what you are watching.',
'CTATEXT':'Join our community and learn how to profit from the news. Book a call to get started.','TRUST':'2,000+ students have learned with us. On the call, we show you your next step.','CTABTN':'BOOK A CALL','CTAURL':'https://www.optionssnipersuniversity.com/book-call-now','PS':'Not sure where to start? We will point you to your next step.','PSLINK':'Book your call here.','SRC':'Yahoo Finance, TipRanks, 24/7 Wall St, FinanceFeeds, TechCrunch, The Wall Street Journal as cited, and Webull'}
logo='https://raw.githubusercontent.com/optionssnipers/wall-street-awards/main/newsletter/osu-logo.png'
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.html','w').write(page(v,logo,'',fonts='',ICON=''))
open('/tmp/nl/render.html','w').write(page(v,'/home/claude/wall-street-awards/newsletter/osu-logo.png','',fonts=fonts,ICON=''))
t=open('/home/claude/wall-street-awards/newsletter/email-plain-text.txt').read()
t=t.replace('[[T3_NAME]] [[T3_MOVE]]','[[T3_NAME]] [[T3_MOVE]]\n'+v['NUMNOTE'])
rep={'[[DATE]]':v['DATE'],'[[HEADLINE]]':re.sub('<[^>]+>','',v['HEADLINE']).replace('&amp;','&'),
'[[One sentence per line.]]':v['NEWS'].replace('. ','.\n'),
'[[T1_NAME]] [[T1_MOVE]]':'NVIDIA PRE -3%+','[[T2_NAME]] [[T2_MOVE]]':'ORACLE PRE -4%+','[[T3_NAME]] [[T3_MOVE]]':'NASDAQ FUT -2%',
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
