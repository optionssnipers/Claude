#!/usr/bin/env python3
"""Daily newsletter builder. Edit ONLY the content fields in dict v (and the plain-text replacements) for today, then run:
   python3 make_daily.py   -> writes /mnt/user-data/outputs/newsletter-<DATE>.html/.txt/-subject.txt/.png
Needs: npm i playwright @fontsource/archivo-black @fontsource/outfit @fontsource/jetbrains-mono in /tmp/sc (done below if missing).
Repo path: /home/claude/wall-street-awards. DATE_TAG below must be today's YYYY-MM-DD."""
import os,subprocess
DATE_TAG='2026-12-03'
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
v={'SUBJ':'Salesforce sinks as futures slip','PRE':'Snowflake jumps, Huang heads to the Senate, and jobs data is on deck.','DATE':'THU DEC 3, 2026','ALT':'Salesforce sinks about 10% as futures slip',
'HEADLINE':f'Salesforce {G}sinks about 10%</span> early as stock futures slip.',
'NEWS':'Salesforce was down about 10% premarket early today, per Reuters and Benzinga. Its fourth-quarter revenue forecast came in below estimates, per both. Snowflake was up about 8% after its own report, per Reuters and Benzinga. Dow futures were down about 0.5%, per Reuters and TipRanks, and S&amp;P 500 futures were also lower. Nvidia slipped premarket ahead of CEO Jensen Huang\'s Senate testimony, per Reuters and TECHi. On Wednesday, the Dow rose about 0.6% while the Nasdaq fell about 0.5%, per Benzinga and Finwire.',
'T1':('SALESFORCE PRE','-10%',RED),'T2':('SNOWFLAKE PRE','+8%',GREEN),'T3':('DOW FUT','-0.5%',RED),
'NUMNOTE':'Early premarket readings, per Reuters, Benzinga and TipRanks. Near 7 AM ET, Webull quotes showed Salesforce down about 9% and Snowflake up about 6%. These can change by the bell.',
'BUL':['Watch the data. Weekly jobless claims are due at 8:30 AM ET and ISM services at 10:00 AM ET, per TipRanks and Benzinga. The November jobs report follows Friday, with about 90,000 jobs expected, per StockTitan and Schwab.','Watch Nvidia at 10:00 AM ET. Huang is due before the Senate Banking Committee, per TECHi and Oninvest. Let the stock react before you judge the headlines.'],
'QA':[('What are traders pricing for the Fed next week?','A quarter-point rate hike is largely priced in, per Reuters. TipRanks put the CME FedWatch odds at 91.5% for the December 8 to 9 meeting. The 10-year Treasury yield was above 5%, per TipRanks and Benzinga. Odds and yields can move fast.')],
'MIDBTN':'BOOK A CALL','NOTE':'Sniper, Salesforce beat estimates last quarter and still sold off early today, per Benzinga. The tape tends to price what comes next, and the outlook came in light. Snowflake raised its outlook and caught a bid, per Investing.com. With the 10-year above 5%, traders may have less patience for a soft forecast. I read the guidance first, then I make my level prove itself after the open. Problem solvers do not panic. They pivot. Hit reply and tell me what you are watching.',
'CTATEXT':'Join our community and learn how to profit from the news. Book a call to get started.','TRUST':'2,000+ students have learned with us. On the call, we show you your next step.','CTABTN':'BOOK A CALL','CTAURL':'https://www.optionssnipersuniversity.com/book-call-now','PS':'Not sure where to start? We will point you to your next step.','PSLINK':'Book your call here.','SRC':'Reuters, Benzinga, TipRanks, TECHi, Oninvest, Finwire, StockTitan, Schwab, Investing.com and Webull'}
logo='https://raw.githubusercontent.com/optionssnipers/wall-street-awards/main/newsletter/osu-logo.png'
open(f'/mnt/user-data/outputs/newsletter-{DATE_TAG}.html','w').write(page(v,logo,'',fonts='',ICON=''))
open('/tmp/nl/render.html','w').write(page(v,'/home/claude/wall-street-awards/newsletter/osu-logo.png','',fonts=fonts,ICON=''))
t=open('/home/claude/wall-street-awards/newsletter/email-plain-text.txt').read()
t=t.replace('[[T3_NAME]] [[T3_MOVE]]','[[T3_NAME]] [[T3_MOVE]]\n'+v['NUMNOTE'])
rep={'[[DATE]]':v['DATE'],'[[HEADLINE]]':re.sub('<[^>]+>','',v['HEADLINE']).replace('&amp;','&'),
'[[One sentence per line.]]':v['NEWS'].replace('. ','.\n'),
'[[T1_NAME]] [[T1_MOVE]]':'SALESFORCE PRE -10%','[[T2_NAME]] [[T2_MOVE]]':'SNOWFLAKE PRE +8%','[[T3_NAME]] [[T3_MOVE]]':'DOW FUT -0.5%',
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
