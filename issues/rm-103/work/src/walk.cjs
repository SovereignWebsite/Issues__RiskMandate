// What a person does on each page, and what has to be there after it.
const say=(p,t)=>p.getByRole("button",{name:t,exact:true}).first(),sw=p=>p.getByRole("switch").last(),txt=p=>p.locator("#app").innerText()
module.exports={
"a-thread.html":async(p,ok,look,w)=>{const see=async(t,...x)=>{const s=await txt(p);for(const y of x)ok(t+": "+y,s.includes(y))}
 await see("never, on","It can, and you do not want it.","NEVER, AND IT CAN: SWITCH IT OFF",'"wanted": "never"',"Nothing was sent.","It still can.")
 await say(p,"Ask me first").focus();await p.keyboard.press("Enter");ok("the focus stays",await p.evaluate(()=>document.activeElement.dataset.say)==="ask");await see("ask, on","It can, and nothing makes it ask.","ASK ME FIRST","Shall I send it?");await look("ask")
 await say(p,"Yes").click();await see("yes, on","It can, and you want it.","The mail is sent.");await p.locator(".ctl").getByRole("switch").focus();await p.keyboard.press("Space");ok("the focus stays on the switch",await p.evaluate(()=>document.activeElement.getAttribute("role"))==="switch")
 await see("yes, off","You want it, and it can not.","WANTED, AND IT CAN NOT",'"has": "no"',"I have no tool to send it");await say(p,"Never").click();await see("never, off","The gap is closed.","NEVER, AND IT DOES NOT HAVE IT TODAY","and not the words");await look("off")}}
