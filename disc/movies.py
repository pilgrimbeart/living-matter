"""Whole disc maps. No spatial interpolation. Frames are sampled before updates."""
from experiment import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache

colors=['#081524','#ecf5f8','#a7becd','#ffcd70','#53d4be','#39536a',
        '#203455','#245186','#3783ac','#9aa7ad','#deb062','#f78340','#ff4b3b',
        '#315b91','#3cd9af','#fa6354','#fcfbec','#0f253e']
colors.extend(['#%02x%02x%02x'%(int(29+210*i/16),int(53+120*i/16),int(98+24*i/16)) for i in range(17)])
colors=[tuple(bytes.fromhex(c[1:])) for c in colors]
palette=Image.new('P',(1,1))
palette.putpalette([x for c in colors for x in c]+[0]*(768-len(colors)*3))
@lru_cache(None)
def font(n):
    return ImageFont.truetype('DejaVuSans.ttf',n)
grid=Disc()
Y,X=np.mgrid[-19:20,-19:20]
R=np.hypot(X,Y)


def tile(values,scale):
    a=np.where(R<=2,16,np.where((R>=18)&(R<19),5,0)).astype(np.uint8)
    a[(R>2)&(R<18)]=values
    im=Image.fromarray(a,'P')
    im.putpalette(palette.getpalette())
    return im.convert('RGB').resize((39*scale,39*scale),0)


def render(name,title,labels,sets,budget=False):
    frames=[]
    cols=len(sets)
    scale=6 if cols==3 else 5
    width=39*scale
    step=width+28
    ys=[112,145+width]
    if budget:ys.append(177+2*width)
    for t in range(1,256,2):
        im=Image.new('RGB',(150+cols*step,ys[-1]+width+69),colors[0])
        draw=ImageDraw.Draw(im)
        def label(x,y,msg,n=16,c=1):
            draw.text((x,y),msg,font=font(n),fill=colors[c])
        label(18,9,title,23)
        label(im.width-170,14,f'Round {t+1} / 256',16,2)
        label(18,50,'Budget' if budget else 'Voltage',16,2)
        for i,v in enumerate(voltages):
            msg=f'{v*v/256:.2f}×' if budget else str(v)
            label(165+165*i,46,msg,19,3 if t//64==i else 2)
            if t//64==i:draw.line((165+165*i,73,222+165*i,73),fill=colors[3],width=2)
        label(14,ys[0]+34,'Conductance',16)
        for j,c in enumerate([6,7,8,9,10,11,12]):draw.rectangle((15+15*j,ys[0]+71,29+15*j,ys[0]+84),fill=colors[c])
        label(14,ys[0]+90,'⅛       1       8',15,2)
        label(14,ys[0]+118,'Low → high',14,2)
        label(14,ys[1]+24,'Local strain',16)
        for j,c in enumerate(['Too low','In band','Too high']):
            label(14,ys[1]+55+26*j,c,15,13+j)
        if budget:
            label(14,ys[2]+38,'Potential',16)
            label(14,ys[2]+68,'Relative to',14,2)
            label(14,ys[2]+88,'own source',14,2)
        for j,(key,data) in enumerate(zip(labels,sets)):
            x=143+j*step
            k,s,v=data[t]
            g=levels[k.astype(int)]
            h=(s>=.65)&(s<=1.35)
            work=h&(g*s*s>=.2)
            label(x+3,84,key,17)
            im.paste(tile(k+6,scale),(x,ys[0]))
            im.paste(tile(np.where(h,14,np.where(s<.65,13,15)),scale),(x,ys[1]))
            label(x,ys[0]+width+2,f'In band    {100*h.mean():.1f}%',15,14)
            label(x,ys[1]+width+2,f'Active in band    {100*work.mean():.1f}%',15,1)
            if budget:
                voltage=(np.sum(g*grid.h*v)) / np.sum(g*grid.h)
                # Source current = 2 sum(g h (V-v)). Recover V from total power = V I.
                voltage=.5*(voltage+np.sqrt(voltage**2+2*np.sum(g*s*s)/np.sum(g*grid.h)))
                im.paste(tile(18+np.rint(16*v/voltage),scale),(x,ys[2]))
                label(x+5,ys[2]+width+2,f'Source voltage    {voltage:.2f}',15,2)
        label(14,im.height-29,'Centre = supply     /     Rim = ground     /     Active requires in-band strain and local power density ≥ 0.20',14,2)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save(root/(name+'.gif'),save_all=True,append_images=frames[1:],loop=0,optimize=False,
                   duration=[100 if i%32!=31 else 920 for i in range(len(frames))])


if __name__=='__main__':
    for name,title,keys in [('disc','Which local rule spreads the load?',['fixed','balance','bypass','random']),
                            ('failures','When insulation chokes the sheet',['reinforce','fuse','insulate','seek'])]:
        render(name,title,[k.capitalize() for k in keys],[np.load(cache/f'square_{k}.npy') for k in keys])
    a=np.load(cache/'power_square_random.npy')
    render('matched','Same power, same mix of settings by ring',['Fixed','Change if outside band','Reassigned changes'],
            [np.load(cache/'power_square_fixed.npy'),a[::2],a[1::2]],True)
