#!/usr/bin/env python3
"""Paint ground-view auroral arcs with diffuse edges and starfields at native 1440p."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'ice-lake'
OUT.mkdir(parents=True, exist_ok=True)

def rgba_field(rgb_sum, illumination):
    # Premultiply the exposure in linear space, then keep the original alpha for layering.
    alpha = 1-np.exp(-illumination)
    rec = np.divide(rgb_sum, np.maximum(.00001, illumination[:,:,None]))
    exposure = np.clip(1 + illumination[:,:,None]*.12, 1, 1.18)
    return np.uint8(np.clip(np.concatenate([rec*exposure,alpha[:,:,None]],axis=2)*255,0,255))

def paint(w, h, portrait: bool):
    rng = np.random.default_rng(82731 if portrait else 82730)
    max_y = int(h*(.46 if portrait else .55))
    y,x = np.ogrid[:max_y,:w]
    u = x.astype('float32')/w
    v = y.astype('float32')/h
    illum = np.zeros((max_y,w), 'float32')
    rgb = np.zeros((max_y,w,3), 'float32')
    def arc(knots, width, strength, color, phase, center=.5, extent=.66, veil_tint=None):
        # Cubic Hermite interpolation makes these ordered points a single sweeping arc,
        # with faint folds rather than a repeated vertical-column texture.
        ys = np.asarray(knots, dtype=np.float32)
        pos = u * (len(ys)-1)
        index = np.minimum(pos.astype(int),len(ys)-2)
        t = pos-index
        m = np.gradient(ys)
        foot = ((2*t**3-3*t*t+1)*ys[index]+(t**3-2*t*t+t)*m[index]
                +(-2*t**3+3*t*t)*ys[index+1]+(t**3-t*t)*m[index+1])
        pleats = .003*np.sin(u*41+phase)+.0018*np.sin(u*87 + np.sin(u*29)*1.2)
        drift = .0027*np.sin(u*21+v*31+phase) + .0011*np.sin(u*71-v*55)
        spread = width*(.88+.14*np.sin(u*23+phase)+.16*np.cos(u*14-phase))
        z = (v-foot-pleats-drift)/spread
        envelope = np.exp(-((u-center)/extent)**4)
        patches = .72 + .15*np.sin(u*19+phase) + .08*np.sin(u*57+v*18+phase)
        patches += .03*np.sin(u*171-v*141+np.sin(u*37))
        core = np.exp(-((z+.08)/.48)**2) * .66
        gauze = np.exp(-((z+.58)/1.58)**2) * .52
        upper = np.exp(-((z+1.5)/2.25)**2) * .20
        wgt = (core + gauze) * strength * envelope * patches
        rgb[:] += wgt[:,:,None]*np.asarray(color,dtype=np.float32)
        illum[:] += wgt
        glow = upper*strength*envelope*(.72+.28*np.cos(u*34+phase))
        rgb[:] += glow[:,:,None]*np.asarray(veil_tint or color,dtype=np.float32)
        illum[:] += glow

    if portrait:
        # Left and right edge portions sweep obliquely, even around a nearly full-width HUD.
        arc([.29,.205,.137,.109,.127,.180,.215],.019,1.28,(.41,1.,.71),.4,.32,.72,(.51,.33,.85))
        arc([.19,.155,.166,.246,.282,.220,.230],.014,.66,(.30,.83,.76),2.8,.80,.50,(.35,.62,.89))
        arc([.337,.292,.256,.259,.313,.307,.291],.009,.36,(.51,.91,.68),4.4,.50,.57)
        arc([.148,.115,.104,.093,.107,.157,.183],.018,.30,(.67,.38,.89),1.2,.32,.58)
    else:
        arc([.346,.292,.199,.159,.169,.216,.259,.212,.163],.030,1.24,(.43,1.,.70),.5,.49,.76,(.48,.32,.82))
        arc([.245,.191,.148,.132,.153,.214,.252,.267,.219],.014,.74,(.23,.86,.77),2.5,.64,.63,(.31,.64,.94))
        arc([.368,.346,.313,.29,.316,.345,.292,.239,.263],.015,.45,(.54,.99,.71),5.1,.68,.57)
        arc([.29,.230,.161,.120,.107,.168,.214,.176,.141],.026,.35,(.65,.38,.90),3.4,.50,.72)
    curtains = Image.new('RGBA',(w,h))
    curtains.paste(Image.fromarray(rgba_field(rgb,illum)), (0,0))
    sky = Image.new('RGBA',(w,h))
    s = ImageDraw.Draw(sky,'RGBA')
    for i in range(275 if not portrait else 239):
        px = float(rng.uniform(3,w-3))
        py = float(rng.uniform(3,max_y*.96))
        rr=float(rng.choice([.65,.85,1.0,1.35,1.8,2.2],p=[.19,.26,.17,.17,.17,.04]))
        c=(223,int(rng.integers(226,251)),255,int(rng.integers(46,209)))
        s.ellipse((px-rr,py-rr,px+rr,py+rr),fill=c)
        if i%36==0:
            s.line((px-7,py,px+7,py),fill=(193,224,255,116),width=1)
            s.line((px,py-8,px,py+8),fill=(193,224,255,141),width=1)
            s.ellipse((px-1.3,py-1.3,px+1.3,py+1.3),fill=(241,253,255,238))
    sky = Image.alpha_composite(sky,curtains)
    name = 'aurora-portrait.webp' if portrait else 'aurora-wide.webp'
    sky.save(OUT/name, 'WEBP', quality=87, method=6, alpha_quality=96, exact=False)

paint(2560,1440,False)
paint(1440,2560,True)
