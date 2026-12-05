import json,re
svg=re.sub(r'<title>.*?</title>','',open('node_modules/simple-icons/icons/coinbase.svg').read())
pts=[52390,52753,54617,53983,52750,51781,51276,52435,53652,53625,52743,52790,52495,51931,51944,51592,51409,51397,50486,51048,50394,51161,51040,51917,51924,51437,51078,50658,50060,48948,48666,48717,47991,45865,45293,44004,43326,43959,44056,44499,44220,44886,44783,45128,44252,44061,43358,41284,41081]
D={"date":"SAT DEC 5, 2026","asof":"8:11 AM ET",
"bg":{"style":2,"pal":0,"hue":0,"seed":40530337,"el":"globe","side":"R"},
"source":"Data: Webull",
"quote":{"name":"BITCOIN  BTC/USD","price":"$41,081","chg":"-21%","label":"PAST 24 HOURS"},
"chart":{"label":"HOURLY, SINCE THU","points":pts,"x":[[0,"THU 9AM ET"],[24,"FRI 9AM"],[48,"SAT 8:11AM"]]},
"company":{"logo":svg,"color":"#0052ff","name":"COINBASE","sym":"NASDAQ: COIN","price":"$91.32","chg":"-6.2%","label":"FRIDAY CLOSE"},
"cover":{"tag":"BREAKING NEWS","h":"Bitcoin sinks to about $41,000","strap":"Encryption fears hit crypto. Reports put it at its lowest since early 2024."},
"ticker":[["BTC","41,081",'-21%'],["ETH","1,258","-20%"],["COIN","91.32","-6.2%"],["MSTR","64.40","-9.2%"]],
"happened":{"h":"Crypto's slide deepens Saturday morning",
"tiles":[["BITCOIN","-21%","PAST 24 HOURS"],["ETHER","-20%","PAST 24 HOURS"],["STRATEGY","-9.2%","FRIDAY CLOSE"]],
"timeline":[["WEDNESDAY","NSA urged a faster switch to quantum-safe encryption after AI firms disclosed new findings."],["FRIDAY","Coinbase closed down 6.2% and Strategy down 9.2%."],["OVERNIGHT","Bitcoin broke toward $42,000, then bounced to around $44,000."],["SAT 8:11 AM","The bounce faded. Bitcoin traded near $41,000."]]},
"means":{"h":"What it means for you",
"items":[["YOUR PORTFOLIO","Bitcoin and crypto stocks can swing hard. Know how much of your money is tied to them."],["YOUR WALLET","Crypto trades all weekend, so balances could keep moving before stocks reopen Monday."],["YOUR EDGE","Split fear from fact. No public evidence shows bitcoin's cryptography has been broken, analysts say."]]},
"qa":{"h":"Your questions, answered",
"items":[["Has bitcoin been hacked?","No public evidence shows its cryptography has been broken, analysts say. Worry about what AI could do is driving fear."],["What did the government say?","On Wednesday the NSA urged national security systems to speed up the switch to quantum-safe encryption."],["Is my money at risk?","Prices can swing fast, in coins and crypto stocks alike. Be wary of anyone rushing you to move your coins."]]}}
open('data.js','w').write('const D='+json.dumps(D)+';')
