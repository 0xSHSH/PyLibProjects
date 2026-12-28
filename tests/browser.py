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
