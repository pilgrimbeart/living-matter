"""Measured states only. Replayed controls branch from each live pre-call sheet."""
from simulate import Circuit, initial, on, cache, root, np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache

d=Circuit(False)
ink='#eaf2f8'
muted='#a9bed1'
bg='#081626'
line='#344b60'
mint='#55e3c2'
gold='#ffcd75'
bad='#ff8466'
cols=['#183049','#233f5c','#2d5271','#3d6886','#517e9d','#6d99b4','#8bafc1']
rail=['#22436b','#2d6c9c','#4f9cc9','#a4b9bf','#ddac65','#ee8247','#ff552f']
palette=Image.new('P',(1,1))
swatches=[bg,ink,muted,line,mint,gold,bad,'#132b43','#4582c1','#ffffff',*cols,*rail]
swatches.extend(['#%02x%02x%02x'%(8+i*14,22+i*14,38+i*13) for i in range(1,16)])
palette.putpalette([x for s in swatches for x in bytes.fromhex(s[1:])]+[0]*(768-3*len(swatches)))


@lru_cache(None)
def font(n,bold=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)


def sheet(draw,xc,yc,scale,colors):
    def disc(x,y,r,c):
        draw.ellipse((x-r,y-r,x+r,y+r),fill=c)
    disc(xc,yc,scale*18.6,line)
    disc(xc,yc,scale*18,bg)
    for x,y,c in zip(d.x,d.y,colors):
        a,b=xc+x*scale,yc+y*scale
        l=scale//2
        draw.rectangle((a-l,b-l,a-l+scale-1,b-l+scale-1),fill=c)
    disc(xc,yc,scale*1.72,ink)


def canvas(w,h):
    im=Image.new('RGB',(w,h),bg)
    draw=ImageDraw.Draw(im)
    def label(x,y,msg,size=16,c=ink,bold=False,center=False):
        draw.text((x,y),msg,font=font(size,bold),fill=c,anchor='ma' if center else 'la')
    return im,draw,label


def save(name,images):
    frames=[]
    times=[]
    for im,ms in images:
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
        times.append(ms)
    frames[0].save(root/(name+'.gif'),save_all=True,append_images=frames[1:],loop=0,
                   duration=times,optimize=False,disposal=1)


def service(rule):
    maps=np.load(cache/f'square_{rule}.npz')
    for j in range(1,7):
        states=[maps[f'{j}_call_{key}'] for key in ['snapshot','self','live']]
        h=states[0][0,3]
        load={1:'Heavy',.5:'Medium',.25:'Light'}[h.max()]
        request=h>0
        for t in [0,*range(1,on,2)]:
            im,draw,label=canvas(924,512)
            label(18,12,'Who needs to adjust?',24,ink,True)
            label(384,17,f'{load} load     /     Request {j} of 6     /     Round {t+1:02} of 32',17,gold)
            label(18,54,'Directed adjustment' if rule=='balance' else 'Random adjustment',16,muted)
            label(281,54,'●  In range',16,mint)
            label(405,54,'●  Out of range',16,bad)
            label(578,54,'Blue cells have no load',16,muted)
            for i,(name,z) in enumerate(zip(['Frozen sheet','Only loaded cells adjust','Every cell can adjust'],states)):
                xc=154+308*i
                label(xc,96,name,17,ink,True,True)
                g,s,_,_,_=z[min(t,len(z)-1)]
                ok=(s>=.65)&(s<=1.35)
                sheet(draw,xc,262,7,[cols[int(k)] for k in g])
                for x,y,v in zip(d.x[request],d.y[request],ok[request]):
                    px,py=xc+7*x,262+7*y
                    draw.ellipse((px-4,py-4,px+4,py+4),fill=mint if v else bad,outline=bg)
                n=ok[request].sum()
                label(xc,405,f'{n} / {request.sum()} in range',20,ink,True,True)
                draw.rectangle((xc-110,440,xc+109,446),fill=line)
                if n:draw.rectangle((xc-110,440,xc-111+round(220*n/request.sum()),446),fill=mint)
            label(18,470,'Each request starts from the same pre-load state in all three panels. White centre supplies power.',15,muted)
            yield im,600 if t==0 else 950 if t==31 else 105


def settle():
    maps=[np.load(cache/f'square_{rule}.npz') for rule in ['random','balance']]
    for j in range(7):
        for name in (['form'] if j==0 else ['call','rest']):
            states=[m[f'{j}_{name}_live'] for m in maps]
            n=len(states[0])
            sample=([0,2,4,8,12,16,24,32,48,64,96,128,160,191] if j==0 else
                    [0,1,2,3,5,7,10,14,20,25,31] if name=='call' else [0,1,3,7,15,23,35,47])
            for t in sample:
                im,draw,label=canvas(840,490)
                desc={'form':'Initial settling','rest':f'Rest after request {j}',
                      'call':f'Request {j}   /   Load {states[0][t,3].max():g}'}[name]
                label(18,12,desc,22,ink,True)
                label(604,15,f'Round {t+1} of {n}',17,gold)
                label(18,53,'All 992 cells   /   White centre supplies power   /   Grey rim is grounded',16,muted)
                for i,arr in enumerate(states):
                    g,s,x,h,v=arr[t]
                    xc=222+i*396
                    label(xc,93,['Random adjustment','Directed adjustment'][i],19,ink,True,True)
                    sheet(draw,xc,262,7,[rail[int(k)] for k in g])
                    for u,w in zip(d.x[x>0],d.y[x>0]):
                        px,py=xc+7*u,262+7*w
                        draw.rectangle((px-2,py-2,px+2,py+2),fill=bg)
                    label(xc,405,f'{int(x.sum())} changed    /    {100*((s>=.65)&(s<=1.35)).mean():.1f}% in band',17,ink,True,True)
                label(24,453,'Conductance    low',15,muted)
                for q,c in enumerate(rail):draw.rectangle((190+q*21,455,210+q*21,469),fill=c)
                label(350,453,'high',15,muted)
                label(444,453,'Dark dots mark cells changing this round',15,muted)
                yield im,480 if t in (0,n-1) else 115


if __name__=='__main__':
    save('service',service('balance'))
    save('random',service('random'))
    save('settling',settle())
