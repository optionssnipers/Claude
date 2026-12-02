#!/usr/bin/env python3
"""Daily newsletter builder. Edit ONLY the content fields in dict v (and the plain-text replacements) for today, then run:
   python3 make_daily.py   -> writes /mnt/user-data/outputs/newsletter-<DATE>.html/.txt/-subject.txt/.png
Needs: npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono in /tmp/sc (done below if missing).
Repo path: /home/claude/wall-street-awards. DATE_TAG below must be today's YYYY-MM-DD."""
import os,subprocess
DATE_TAG='2026-12-02'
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
v={'SUBJ':'Nasdaq futures slide as AI rebound stalls','PRE':'Nvidia in focus, the 10-year yield above 5%, and jobs data on deck.','DATE':'WED DEC 2, 2026','ALT':'Nasdaq futures slide as the AI rebound stalls',
'HEADLINE':f'Nasdaq futures {G}slide about 1%</span> as the AI rebound stalls.',
'NEWS':'Nasdaq 100 futures were down about 1% early today, per Reuters and Yahoo Finance. S&amp;P 500 futures were down about 0.3%, while Dow futures were slightly higher, per both. Nvidia fell about 2% or more premarket as lawmakers questioned CEO Jensen Huang on national security, per Reuters and Yahoo Finance. That follows Tuesday, when the Nasdaq rose about 1.3% and the S&amp;P 500 rose about 0.8%, per Stocktwits and Sina Finance. Separately, Warren Buffett died Tuesday at age 96, Berkshire Hathaway said, per CNBC and Reuters.',
'T1':('NASDAQ FUT','-1.0%',RED),'T2':('NVIDIA PRE','-2%+',RED),'T3':('DOW FUT','+0.1%+',GREEN),
'NUMNOTE':'Early premarket moves, per Reuters and Yahoo Finance. Nvidia was down 2% (Yahoo Finance) to 2.4% (Reuters). Dow futures were up 0.1% (Yahoo Finance) to 0.25% (Reuters). These can change by the bell.',
'BUL':['Watch the jobs data. The ADP private payrolls report is due at 8:15 AM ET today, per MT Newswires. The November jobs report follows Friday, per Reuters.','Watch rates and Nvidia. The 10-year Treasury yield was above 5%, per Yahoo Finance and MT Newswires. Huang is due to testify in the Senate on Thursday, per Reuters and Yahoo Finance.'],
'QA':[('Could the Fed raise rates by more next week?','Traders priced about a 10% chance of a half-point hike, per CME FedWatch as cited by Reuters and Yahoo Finance. Yahoo Finance said a quarter-point hike was still heavily favored. Odds can move fast.')],
'MIDBTN':'BOOK A CALL','NOTE':'Sniper, the AI bounce is getting tested this morning. Nasdaq futures are down about 1% while Dow futures are slightly green, per Reuters and Yahoo Finance. That split can mean the pressure sits mostly in tech. Yields matter because a 10-year above 5% can shrink what traders pay for future growth. I will not guess the open. I wait for the jobs data, then I watch whether my level holds. Problem solvers do not panic. They pivot. Hit reply and tell me what you are watching.',
'CTATEXT':'Join our community and learn how to profit from the news. Book a call to get started.','TRUST':'2,000+ students have learned with us. On the call, we show you your next step.','CTABTN':'BOOK A CALL','CTAURL':'https://www.optionssnipersuniversity.com/book-call-now','PS':'Not sure where to start? We will point you to your next step.','PSLINK':'Book your call here.','SRC':'Reuters, Yahoo Finance, MT Newswires, CNBC, Stocktwits and Sina Finance'}
logo='https://raw.githubusercontent.com/optionssnipers/wall-street-awards/main/newsletter/osu-logo.png'
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.html','w').write(page(v,logo,'',fonts='',ICON=''))
open('/tmp/nl/render.html','w').write(page(v,'/home/claude/wall-street-awards/newsletter/osu-logo.png','',fonts=fonts,ICON=''))
t=open('/home/claude/wall-street-awards/newsletter/email-plain-text.txt').read()
rep={'[[DATE]]':v['DATE'],'[[HEADLINE]]':re.sub('<[^>]+>','',v['HEADLINE']).replace('&amp;','&'),
'[[One sentence per line.]]':v['NEWS'].replace('. ','.\n'),
'[[T1_NAME]] [[T1_MOVE]]':'NASDAQ FUT -1.0%','[[T2_NAME]] [[T2_MOVE]]':'NVIDIA PRE -2%+','[[T3_NAME]] [[T3_MOVE]]':'DOW FUT +0.1%+',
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
