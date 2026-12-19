alert('JS LOADED')
function like(){likes++;document.getElementById("likes").textContent=likes}
let likes=0
function greet(){let n=document.getElementById("name").value;document.getElementById("welcome").textContent="Welcome "+n}
function genPass(){let c="ABCDEFGH123456789";let p="";for(let k=0;k<12;k++){p+=c[Math.floor(Math.random()*c.length)]}document.getElementById("pass").textContent=p}
function doCalc(){try{document.getElementById("calcResult").textContent="= "+eval(document.getElementById("calc").value)}catch(e){document.getElementById("calcResult").textContent="Error"}}
let sec=0,timer=null;function startStop(){if(timer){clearInterval(timer);timer=null}else{timer=setInterval(function(){sec++;document.getElementById("stopwatch").textContent=sec+"s"},1000)}}function resetStop(){clearInterval(timer);timer=null;sec=0;document.getElementById("stopwatch").textContent="0s"}
function flip(pick){let r=Math.random()<0.5?"Head":"Tail";document.getElementById("coin").textContent=r;document.getElementById("coinResult").textContent="It be "+r}
function roll(){let n=Math.floor(Math.random()*6)+1;document.getElementById("dice").textContent=n;document.getElementById("diceResult").textContent="You roll "+n}
let wins=0,losses=0;function play(u){let ch=["Rock","Paper","Scissors"];let co=ch[Math.floor(Math.random()*3)];document.getElementById("rpsResult").textContent="You "+u+", Comp "+co}
let secNum=5;function checkGuess(){let g=document.getElementById("guess").value;document.getElementById("result").textContent=g==secNum?"Correct!":"Try again!"}
function newJoke(){document.getElementById("joke").textContent="Why WiFi like suya? Everybody dey fight for am!"}
function newQuote(){document.getElementById("quote").textContent="Dev na next big hacker!"}
function addTask(){let t=document.getElementById("task").value;let li=document.createElement("li");li.textContent=t;document.getElementById("list").appendChild(li)}
let secNum=5;function checkGuess(){let g=document.getElementById("guess").value;document.getElementById("result").textContent=g==secNum?"Correct!":"Try again!"}
function newJoke(){document.getElementById("joke").textContent="Why WiFi like suya? Everybody dey fight for am!"}
function newQuote(){document.getElementById("quote").textContent="Dev na next big hacker!"}
function addTask(){let t=document.getElementById("task").value;let li=document.createElement("li");li.textContent=t;document.getElementById("list").appendChild(li)}
function magic(){document.body.style.background="purple"}
function secret(){let p=prompt("Enter password:");if(p=="dev"){alert("Dev na next big hacker!")}}
function updateClock(){document.getElementById("clock").textContent=new Date().toLocaleTimeString()}setInterval(updateClock,1000)
