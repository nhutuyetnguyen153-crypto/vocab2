import asyncio,subprocess,sys
from playwright.async_api import async_playwright
from PIL import Image
srv=subprocess.Popen([sys.executable,'-m','http.server','8799'],stdout=-3,stderr=-3)
W=[{'en':e,'vi':v} for e,v in [('apple','quả táo'),('book','quyển sách'),('moon','mặt trăng'),('river','dòng sông'),('lamp','cái đèn'),('fox','con cáo'),('ice cream','kem')]]
SET={'id':'a','name':'Bài 1','words':W}
async def main():
    await asyncio.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':390,'height':780}); g=await c.new_page(); e=[]
        g.on('pageerror',lambda x:e.append(str(x)))
        await g.goto('http://localhost:8799/index.html'); await g.wait_for_selector('#new')
        await g.screenshot(path='s0.png')
        await g.evaluate("s=>{sets=[s];return save().then(home)}",SET)
        await g.evaluate("menu(sets[0])"); await g.screenshot(path='s1.png')
        n=await g.evaluate("GAMES.length"); print('games',n)
        # tăng tốc hẹn giờ để thử nhanh
        await g.evaluate("const o=window.setTimeout;window.setTimeout=(f,ms)=>o(f,Math.min(ms,30))")
        for i in range(n):
            res=await g.evaluate("""async i=>{const zz=ms=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
              play(sets[0],i,'T',home);let k=0,miss=0,phases=new Set();
              while(screen!='end'&&k++<1500){if(screen=='intro'){startRound();phases.add(run.phase)}
                else if(screen=='play'&&!lock){if(!miss){miss=1;const w=L[0];lose(100,200,w)}else S.auto?.()}
                await zz()}
              return [screen,[...phases].join(''),run.right,run.wrong,run.grade,k]}""",i)
            print(i,await g.evaluate("i=>GAMES[i].name",i),res,e[:2])
            if i==0: await g.screenshot(path='s3.png')
        # link học sinh chỉ 1 trò
        await g.evaluate("exit();share(sets[0],3)"); await g.wait_for_selector('#lk'); link=await g.input_value('#lk'); print('link',len(link))
        s=await c.new_page(); s.on('pageerror',lambda x:e.append(str(x))); await s.goto(link); await s.wait_for_selector('#who'); await s.screenshot(path='s2.png')
        print('student games buttons',await s.locator('[data-p]').count()); await s.fill('#who','An'); await s.click('#go'); await s.wait_for_timeout(500); await s.screenshot(path='s4.png')
        await g.evaluate("board()"); await g.screenshot(path='s5.png')
        shots=[]
        await g.goto('http://localhost:8799/index.html'); await g.wait_for_selector('#new')
        for i in range(n):
            await g.evaluate("i=>{play(sets[0],i,'T',home);startRound()}",i); await g.wait_for_timeout(1800); await g.screenshot(path=f'p{i}.png')
        print('errors',e[:4]); await b.close()
    c=Image.new('RGB',(6*200,3*400),'white')
    for i in range(17): c.paste(Image.open(f'p{i}.png').convert('RGB').resize((195,390)),((i%6)*200,(i//6)*400))
    c.save('17-tro.png')
    c=Image.new('RGB',(5*395,780),'white')
    for i,f in enumerate(['s0','s1','s2','s3','s5']): c.paste(Image.open(f+'.png').convert('RGB'),(i*395,0))
    c.save('giao-dien.png')
asyncio.run(main()); srv.kill()
