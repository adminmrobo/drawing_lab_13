# 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요). 직접 조작하기 전에는 미션이 판정되지 않아야 하고, 조작하면 판정돼야 한다.
import asyncio
from playwright.async_api import async_playwright
async def setr(page,sc,name,v):
    await page.evaluate("([sc,n,v])=>{const e=document.querySelector('#'+sc+' [name=\"'+n+'\"]');if(e.type==='checkbox'){e.checked=v;}else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}",[sc,name,v])
async def done(page,sc): return await page.evaluate("sc=>[...document.querySelectorAll('#'+sc+' .missions li')].map(l=>l.classList.contains('done'))",sc)
CBS=['teeth','blush','sweat','gloom','pale','jolt','tear','dark','bubble','shake']
TARGETS={'shyangry':dict(bIn=-0.7,bGap=0.6,open=1.05,focus=0,mC=-0.4,mO=0.2,teeth=True,blush=True,sweat=True),
 'drunk':dict(bIn=0.2,bGap=0,open=0.6,focus=0.8,mC=0.7,mO=0.4,blush=True,bubble=True),
 'tired':dict(bIn=0.3,bGap=0,open=0.45,focus=0,mC=-0.2,mO=0.15,dark=True,sweat=True),
 'cold':dict(bIn=0.3,bGap=0.7,open=0.55,focus=0,mC=0,mO=0.2,teeth=True,pale=True,shake=True)}
async def main():
    ok=True
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        page=await b.new_page(locale="ko-KR");await page.route('**/fonts.g*/**',lambda r: r.abort())
        errs=[];page.on("pageerror",lambda e: errs.append(str(e)))
        await page.goto("http://localhost:8765/practice/index.html#assemble");await page.wait_for_timeout(800)
        r0=await done(page,'assemble');print('assemble before',r0);ok&=not any(r0)
        for t,vals in TARGETS.items():
            await setr(page,'assemble','target',t)
            for n in CBS: await setr(page,'assemble',n,vals.get(n,False))
            for n,v in vals.items():
                if n not in CBS: await setr(page,'assemble',n,v)
        r=await done(page,'assemble');print('assemble after',r);ok&=all(r)
        await page.click('.tabs button[data-t=guess]')
        r0=await done(page,'guess');print('guess before',r0);ok&=not any(r0)
        for _ in range(60):
            ans=await page.get_attribute('#guess .g1','data-ans')
            await page.click(f'#guess [data-e={ans}]');await page.wait_for_timeout(650)
        r=await done(page,'guess');print('guess after',r);ok&=all(r)
        await page.click('.tabs button[data-t=workshop]')
        r0=await done(page,'workshop');print('workshop before',r0);ok&=not any(r0)
        for vals in (dict(scene='shy',base='shysmile',gaze='away',item='blush2',gest='cheek',who='haru',frame='bust'),dict(scene='tired',base='tired',gaze='down',item='dark1',gest='chin',who='haru',frame='bust')):
            for n,v in vals.items(): await setr(page,'workshop',n,v)
        r=await done(page,'workshop');print('workshop after',r);ok&=all(r)
        await page.click('.tabs button[data-t=desk]')
        SYM=['화난 것','내려다봐','입에 아무것도','입이 웃지 않아','모두 붙었다','땀이 줄줄','놀란 것 같다','번이 하나']
        CA=['① 바탕 표정이 다름(화남)','② 시선이 내려다봄','④ 먹는 중의 볼·소품 없음','① 눈과 입의 엇갈림 없음','③ 아이템 과다','③ 아이템이 장면과 반대','③ 아이템 없음','⑤ 고정값·나이 흔들림']
        r0=await done(page,'desk');print('desk before',r0);ok&=not any(r0)
        for _ in range(60):
            sym=await page.text_content('#desk .sym');k=[i for i,s in enumerate(SYM) if s in sym][0]
            await page.click(f"#desk .deskopts button:text-is('{CA[k]}')");await page.wait_for_timeout(560)
        r=await done(page,'desk');print('desk after',r);ok&=all(r)
        await page.goto("http://localhost:8765/practice/sheet.html");await page.wait_for_timeout(600)
        n=await page.evaluate("document.querySelectorAll('.tsheet .tcut').length");print('sheet cells',n);ok&=n==12
        await page.click('[data-mode=sample]');await page.wait_for_timeout(200)
        t=await page.text_content('.tsheet');good='잠 깬 얼굴' in t and '맛있음' in t;print('sheet sample',good);ok&=good
        print('errors',errs);ok&=not errs
        await b.close()
    print('미션 점검 통과' if ok else '미션 점검 실패')
asyncio.run(main())
