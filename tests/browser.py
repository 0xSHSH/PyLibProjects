from pathlib import Path
Path("screens").mkdir(exist_ok=True)
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    p=browser.new_page()
    p.goto(os.getenv("LIVE_URL","http://127.0.0.1:8123/"))
    errors=p.evaluate("""async()=>{
    const r=runner(), errors=[]
    const {items}=await (await fetch('data.json')).json()
    if(items.length<336)throw Error('Missing programs')
    for(const v of items){
      try{
        const actual=await r.run(v.source,v.sample)
        if(actual!==v.expected)errors.push([v.title,actual.slice(0,120),v.expected.slice(0,120)])
      }catch(e){errors.push([v.title,String(e)]);if(errors.length>=5)break}
    }
    r.stop()
    return errors
    }""")
    assert not errors,errors[:10]
    print('All browser samples verified')
    for width in (1440,390):
        page=browser.new_page(viewport={"width":width,"height":990})
        page.set_default_timeout(60000)
        problems=[]
        page.on("pageerror",lambda e:problems.append(str(e)))
        page.goto(p.url)
        page.wait_for_selector(".card")
        if width==390:
            page.click("#theme")
        page.screenshot(path=f"screens/library-{width}.png")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        page.fill("#search","Rule cellular")
        page.locator(".card").first.click()
        page.click("#save")
        page.click("#check")
        page.wait_for_selector("#output:has-text('Sample passed')")
        page.screenshot(path=f"screens/editor-{width}.png")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        page.fill("#input","oops")
        page.click("#run")
        page.wait_for_selector("#output:has-text('ValueError')")
        page.fill("#code","while True: pass")
        page.click("#run")
        page.click("#stop")
        page.wait_for_selector("#output:has-text('Stopped')")
        page.fill("#code","print(input().upper())")
        page.click("#run")
        page.wait_for_selector("#output:has-text('OOPS')")
        page.click("#reset")
        if width == 1440:
            page.fill("#code", "while True: pass")
            page.click("#run")
            page.wait_for_selector("#output:has-text('Execution stopped')")
            page.click("#reset")
        with page.expect_download() as dl:
            page.click("#download")
        assert dl.value.suggested_filename.endswith(".py")
        page.reload()
        page.click("a[href='#saved']")
        page.wait_for_selector(".card")
        page.click("a[href='#path']")
        page.wait_for_selector(".stats:has-text('10 XP')")
        page.select_option("#plan","100")
        assert page.locator("li").count()==100
        page.click("a[href='#archive']")
        page.wait_for_selector(".card")
        assert page.locator(".card").count()==26
        assert not problems,problems
        page.close()
