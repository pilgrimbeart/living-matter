"""Compare 0.1 ms closure bins under the same constant DC supply."""
from plate import run, np, free
from movies import canvas,ink,gold,teal,muted
from PIL import Image


def record(seed,us):
    _,s,h = map(np.array,zip(*run(3,seed,us,shade=False,fine=True)))
    count = h.sum((1,2))
    print(seed,us,'distinct',h.any(0).sum(),'peak',count.max(),'mean',count.mean(),
          'peak/mean',count.max()/count.mean(),flush=True)
    return s,h,count


def film():
    rows = [record(seed,50) for seed in (0,17)]
    frames = []
    for k in range(200):
        im,d,label = canvas(894,625)
        label(20,10,'Which cells fire together at 3 V?',24)
        label(742,12,f'{160+(k+1)/10:.1f} ms',20,teal)
        for i,(s,h,count) in enumerate(rows):
            left = 20+i*446
            label(left,54,['Identical thresholds','Thresholds ±1%'][i],19)
            label(left+316,55,str(count[k]),18,gold)
            rgb = np.zeros((*free.shape,3),np.uint8)
            rgb[:]=(12,24,39)
            rgb[free]=(35,61,88)
            rgb[s[k]&free]=(38,147,156)
            rgb[h[k]>0]=(255,215,86)
            im.paste(Image.fromarray(rgb).resize((404,404),Image.Resampling.NEAREST),(left,88))
            d.ellipse((left,88,left+403,491),outline='#7186a1')
            d.rectangle((left,510,left+402,575),fill='#1c3144')
            for t,c in enumerate(count[:k+1]):
                if c:
                    x = left+2*t
                    d.line((x,575,x,575-64*c/max(a[2].max() for a in rows)),fill=gold,width=2)
        label(20,588,'Yellow = closed in the last 0.1 ms     •     Teal = on     •     Bars count closures on the same scale',16,muted)
        if not frames:
            palette = im.quantize(128)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save('studies/synchrony.gif',save_all=True,append_images=frames[1:],
                   duration=[50]*199+[700],loop=0,optimize=False)


if __name__ == '__main__':
    film()
    for seed in (0,17,23):
        record(seed,25)
