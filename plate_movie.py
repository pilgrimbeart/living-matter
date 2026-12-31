"""Whole-sheet and tracking views. Yellow marks two or more closures per 10 ms."""
from PIL import Image
import numpy as np
from movies import canvas,ink,gold,teal,muted
from plate import run,free,contact,patch,shadow

bg = '#0c1827'
pink = '#ff96aa'


def film(name,source,s,h,moving=False):
    frames = []
    start,end = 20,118 if moving else 90
    for k in range(len(s)):
        cut = start<=k<end
        cx,cy = (26+min(48,max(0,(k-20)//2)),65) if moving else (72,50)
        region = shadow(k) if moving and cut else patch
        if moving and not cut:
            yy,xx = np.ogrid[:101,:101]
            region = (xx-cx)**2+(yy-cy)**2<=25
        fires = h[k]>=2
        rgb = np.zeros((*free.shape,3),np.uint8)
        rgb[:]=(12,24,39)
        rgb[free]=(35,61,88)
        rgb[s[k]&free]=(38,147,156)
        rgb[h[k]==1]=(255,150,170)
        rgb[fires]=(255,215,86)
        im,d,label = canvas(962,677)
        title = 'Moving the shadow' if moving else 'Cutting the local power feed'
        label(20,10,title,25)
        label(596,13,f'{source:g} V',21,teal)
        label(803,13,f'{10*k+10:4d} ms',21)
        label(19,56,'Whole sheet   /   7,812 cells',18,muted)
        label(550,56,'Tracking view' if moving else 'Patch detail',18,muted)
        label(755,56,'FEED CUT' if cut else 'FEED ON',18,pink if cut else teal)
        im.paste(Image.fromarray(rgb).resize((505,505),Image.Resampling.NEAREST),(18,87))
        d.ellipse((18,87,522,591),outline='#7992ad')
        line = pink if cut else ink
        xx,yy=20+cx*5,89+cy*5
        d.rectangle((xx-42,yy-42,xx+42,yy+42),outline=line,width=2)
        crop = np.s_[cy-8:cy+9,cx-8:cx+9]
        im.paste(Image.fromarray(rgb[crop]).resize((391,391),Image.Resampling.NEAREST),(550,87))
        for off in range(0,392,23):
            d.line((550+off,87,550+off,478),fill=bg)
            d.line((550,87+off,941,87+off),fill=bg)
        for j,i in np.argwhere(fires[crop]):
            a,b = 561+23*i,98+23*j
            d.ellipse((a-3,b-3,a+3,b+3),fill=bg)
        p = region[crop]
        for j,i in np.argwhere(p):
            a,b = 550+23*i,87+23*j
            for dj,di in ((-1,0),(1,0),(0,-1),(0,1)):
                if not p[j+dj,i+di]:
                    c,e = a+(di>0)*23,b+(dj>0)*23
                    d.line((c,e,c+23*abs(dj),e+23*abs(di)),fill=line,width=2)
        label(550,492,'Repeaters in the last 10 ms',18)
        label(550,524,'Inside outline',17,muted)
        label(762,524,'Whole sheet',17,muted)
        label(550,550,f'{fires[region].sum()} / 81',24,gold)
        label(762,550,f'{fires.sum():,}',24,gold)
        for x,color,txt in [(20,'#233d58','Off'),(123,'#26939c','On'),(218,pink,'One closure'),(417,gold,'Two or more')]:
            d.rectangle((x,609,x+16,625),fill=color)
            label(x+24,605,txt,17)
        label(20,642,'Direct feed',15,muted)
        for a,b,col in [(0,start,teal),(start,end,pink),(end,len(s),teal)]:
            d.rectangle((135+804*a/len(s),647,135+804*b/len(s),654),fill=col)
        a = 135+804*(k+1)/len(s)
        d.line((a,637,a,663),fill=ink,width=3)
        if not frames:
            palette = im.quantize(128)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save('studies/'+name+'.gif',save_all=True,append_images=frames[1:],
                   duration=[70]*(len(frames)-1)+[850],loop=0,optimize=False)


if __name__ == '__main__':
    for name,source,moving in [('plate',3,False),('shadow',6.2,False),('moving',6.2,True)]:
        _,s,h = map(np.array,zip(*run(source,moving=moving)))
        film(name,source,s,h,moving)
