<!DOCTYPE html>
<html lang="ur">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mr Jawad - Swat Cyber King</title>
<style>
body{background:#0a0a0a;color:white;font-family:Arial;text-align:center;padding:15px}
h1{color:#00ff00;font-size:26px} h2{color:yellow}
.box{background:#1a1a1a;border:2px solid #00ff00;border-radius:15px;padding:15px;margin:15px 0}
input{width:90%;padding:12px;border-radius:10px;border:none;margin:5px;font-size:16px}
button{background:#00ff00;color:black;padding:12px 20px;border:none;border-radius:10px;font-weight:bold;font-size:16px;margin:5px;cursor:pointer}
.red{background:red;color:white} .yellow{background:yellow}
.result{background:#000;border:1px solid yellow;padding:10px;border-radius:10px;margin-top:10px;text-align:left;white-space:pre-wrap}
a{color:#00ff00}
</style>
</head>
<body>
<h1>👑 Mr Jawad - Swat Cyber Security King</h1>
<p>💖 Larkiyon Ko Bachane Wala 💖</p>
<p>WhatsApp: 0326 9433361 | GitHub: jawadoror786-arch</p>

<div class="box"><h2>1. UNKNOWN NUMBER PATA KARO</h2>
<input id="num" placeholder="Number likho 0300...">
<button onclick="checkNum()">PATA KARO</button>
<div id="r1" class="result">Yahan result ayega...</div></div>

<div class="box"><h2>2. IP TRACKER</h2>
<input id="ip" placeholder="IP likho 39.40.1.1">
<button onclick="checkIP()">TRACK KARO</button>
<div id="r2" class="result">Yahan result ayega...</div></div>

<div class="box"><h2>3. WEBSITE INFO</h2>
<input id="web" placeholder="Website likho google.com">
<button onclick="checkWeb()">INFO NIKALO</button>
<div id="r3" class="result">Yahan result ayega...</div></div>

<div class="box"><h2>4. LINK CHECKER - SCAM HAI?</h2>
<input id="link" placeholder="Link paste karo">
<button onclick="checkLink()">CHECK KARO</button>
<div id="r4" class="result">Yahan result ayega...</div></div>

<div class="box"><h2>5. SCAM DETECTOR</h2>
<input id="msg" placeholder="Message paste karo - Jeet gaye ho...">
<button onclick="checkScam()">SCAM CHECK</button>
<div id="r5" class="result">Yahan result ayega...</div></div>

<div class="box"><h2>6. NUMBER GAME</h2>
<p>Main ne 1 se 10 me number socha hai!</p>
<input id="guess" type="number" placeholder="1-10">
<button onclick="checkGuess()">GUESS KARO</button>
<div id="r6" class="result">Guess karo...</div></div>

<div class="box" style="border-color:red"><h2>7. 🚨 CHUPKE SOS - KHATRE ME HO?</h2>
<p>Fake Call ayegi, bahana mil jayega!</p>
<button class="red" onclick="sos()">🚨 SOS DABAO</button>
<div id="r7" class="result">Safe ho...</div></div>

<div class="box"><h2>8. MERI INFO</h2>
<button class="yellow" onclick="myInfo()">MERI INFO DEKHO</button>
<div id="r8" class="result">...</div></div>

<script>
function checkNum(){let n=document.getElementById('num').value;if(!n){alert('Number likho!');return}
let op='';if(n.startsWith('0300')||n.startsWith('0301')||n.startsWith('0302'))op='Jazz / Warid';else if(n.startsWith('031'))op='Zong';else if(n.startsWith('032'))op='Warid / Jazz';else if(n.startsWith('033'))op='Ufone';else if(n.startsWith('034'))op='Telenor';else if(n.startsWith('035'))op='Scom';else op='Pata nahi';
document.getElementById('r1').innerText='Number: '+n+'\nOperator: '+op+'\nCity: Pakistan (Swat / Peshawar Possible)\n\n⚠️ Sirf Operator pata chalta hai. Naam ke liye PTA / Police ko report karo.'}
async function checkIP(){let ip=document.getElementById('ip').value;if(!ip){alert('IP likho!');return}document.getElementById('r2').innerText='Check ho raha hai...';try{let r=await fetch('https://ipapi.co/'+ip+'/json/');let d=await r.json();document.getElementById('r2').innerText='IP: '+d.ip+'\nCity: '+d.city+'\nRegion: '+d.region+'\nCountry: '+d.country_name+'\nISP: '+d.org}catch(e){document.getElementById('r2').innerText='IP nahi mila, sahi IP likho.'}}
function checkWeb(){let w=document.getElementById('web').value;if(!w){alert('Website likho!');return}document.getElementById('r3').innerText='Website: '+w+'\nCheck karo:\nhttps://who.is/whois/'+w+'\n\nWahan se Owner, Date sab pata chalega.'}
function checkLink(){let l=document.getElementById('link').value.toLowerCase();let score=0;if(l.includes('free'))score+=30;if(l.includes('win')||l.includes('jeet'))score+=30;if(l.includes('bit.ly')||l.includes('tinyurl'))score+=20;if(l.includes('login')||l.includes('verify'))score+=20;if(score>=50)document.getElementById('r4').innerText='🚨 KHATRA! '+score+'% Scam lag raha hai! Mat kholo!';else if(score>=20)document.getElementById('r4').innerText='⚠️ Shak hai '+score+'% - Soch ke kholo';else document.getElementById('r4').innerText='✅ Theek lag raha hai '+score+'%'}
function checkScam(){let m=document.getElementById('msg').value.toLowerCase();if(m.includes('jeet')||m.includes('inaam')||m.includes('lottery')||m.includes('otp')||m.includes('password')||m.includes('bhejo'))document.getElementById('r5').innerText='🚨 YE SCAM HAI! Bilkul reply mat karo! Block karo!';else document.getElementById('r5').innerText='✅ Abhi tak Scam nahi lag raha, phir bhi OTP kabhi mat dena!'}
let secret=Math.floor(Math.random()*10)+1;
function checkGuess(){let g=document.getElementById('guess').value;if(g==secret){document.getElementById('r6').innerText='🎉 JEET GAYE! Number tha '+secret;secret=Math.floor(Math.random()*10)+1}else if(g<secret)document.getElementById('r6').innerText='Bara number socho!';else document.getElementById('r6').innerText='Chota number socho!'}
function sos(){document.getElementById('r7').innerText='🚨 SOS ON!\n\nAbhi tumhare paas Fake Call ayegi jese Ami ki call hai.\nBolo: "G Ami, main aa rahi hun!"\nAur wahan se nikal jao!\n\nAgar sach me khatra hai to 15 par call karo!';alert('FAKE CALL: Ami calling... G Ami, aa rahi hun! Bolo aur nikal jao!')}
function myInfo(){document.getElementById('r8').innerText='Naam: Mr Jawad\nCity: Swat / Peshawar\nKaam: Larkiyon ko bachana\nWhatsApp: 0326 9433361\nMission: Cyber Security King 👑'}
</script>
</body>
</html>
