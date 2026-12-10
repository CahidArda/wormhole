"""Render og.png, the 1200x630 link-preview image.

It is the live page: the wormhole is ray traced in headless Chrome at orbit distance, the
controls are hidden and the title is set in the page's own type. The throat is drawn at the
centre of the window, so the window is made wider than the card and cropped on the right:
twice the throat's x, which is set halfway between the end of the text and the right edge.
Run it by hand when you want a new preview (it does not change on its own):

    pip install playwright && playwright install chromium
    python3 og.py
"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
W, H = 1200, 630
L, THETA = 5.5, 0.9  # distance in throat radii, and how far round the orbit (radians)

COMPOSE = r"""
([W, H, th]) => {
  theta = th; drawnTheta = th;   // the page's own orbit angle
  const st = document.createElement('style');
  st.textContent = `
    .top, .bottom, #arrow, #infoBtn, #about { display:none !important; }
    #og { position:fixed; left:0; top:0; width:${W}px; height:${H}px; pointer-events:none;
          background:linear-gradient(90deg, rgba(4,4,6,.9) 0%, rgba(4,4,6,.72) 30%, rgba(4,4,6,0) 56%); }
    #og .fg { position:absolute; left:76px; top:0; bottom:0; width:520px; display:flex; flex-direction:column; padding:78px 0 70px; }
    #og h1 { margin:auto 0 0; font:500 108px/1 "EB Garamond",Georgia,serif; letter-spacing:.05em; color:#ece5d6; }
    #og p { margin:22px 0 0; font:italic 400 31px/1.3 "EB Garamond",Georgia,serif; color:#ece5d6; text-shadow:0 1px 10px #000; }
    #og .url { margin-top:auto; font:400 15px/1 "JetBrains Mono",ui-monospace,monospace; letter-spacing:.16em; text-transform:uppercase; color:#b3a998; }
    #og .url b { color:#c2553a; font-weight:400; padding-right:10px; }`;
  document.head.appendChild(st);
  const og = document.createElement('div');
  og.id = 'og';
  og.innerHTML = `<div class="fg">
      <h1>Wormhole</h1>
      <p>A ray-traced wormhole you can fly through, orbit and spiral around.</p>
      <div class="url"><b>&#x203a;</b>wormhole.cahidarda.com</div>
    </div>`;
  document.body.appendChild(og);
}
"""


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        await pg.goto((ROOT / "index.html").resolve().as_uri() + f"?l={L}&focus=1")
        await pg.evaluate("document.fonts.ready")
        await pg.evaluate(COMPOSE, [W, H, THETA])
        text_end = await pg.evaluate("Math.max(...[...document.querySelectorAll('#og .fg > *')].map(e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect().right; }))")
        cx = (text_end + W) / 2
        await pg.set_viewport_size({"width": round(2 * cx), "height": H})
        print(f"text ends at {text_end:.0f}px, throat at {cx:.0f}px")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=str(ROOT / "og.png"), clip={"x": 0, "y": 0, "width": W, "height": H})
        await b.close()


asyncio.run(main())
