"""Each tile is an entire sheet. Time windows are explicitly labelled."""
from symmetry import *
from PIL import Image,ImageDraw
from movies import font


def simulate(d,r,flat):
    state,p=start(d,32,1,flat)
    obs,_,frames=evolve(state,np.r_[p,np.full(960,1.35)],r,film=True)
    return frames&1,frames>>1,obs


def movie(variable):
    sets=[simulate(d,2,False) for d in drives] if variable else [simulate('steady',r,flat) for r,flat in [(0,False),(2,False),(2,True)]]
    labels=['Steady','Alternating','Broadband'] if variable else ['Original gate','Feedback + tiny noise','Feedback + flat start']
    title='Same rule, different power histories' if variable else 'Can tiny differences sustain switching?'
    windows=[(t,12) for t in range(12,961,12)] if variable else [(t,4) for t in range(4,81,2)]
    windows+=[(t,24) for t in range(984 if variable else 120,1681,48)]
    if windows[-1][0]!=1680:windows.append((1680,24))
    palette=Image.new('P',(1,1))
    colors=[(10,23,39),(238,246,251),(153,184,204),(255,212,105),(89,217,201)]
    for target in [(255,213,101),(66,216,199)]:
        colors.extend([tuple(round(a+(b-a)*t/16) for a,b in zip((22,44,68),target)) for t in range(17)])
    palette.putpalette([v for c in colors for v in c]+[0]*(768-len(colors)*3))
    frames=[]
    for t,w in windows:
        im=Image.new('RGB',(874,623),colors[0])
        draw=ImageDraw.Draw(im)
        def label(x,y,msg,n=16,c=1):draw.text((x,y),msg,font=font(n),fill=colors[c])
        label(18,12,title,23)
        label(641,16,f'Steps {t-w+1}–{t}',18,4)
        label(18,50,('Different supplies' if t<=720 else 'All sheets now at 1.35') if variable else 'Uniform supply of 1.35 per site per step',16,2)
        for i,desc in enumerate(['Switching','Admitting']):
            label(15,192+i*242,desc,17,3+i)
            label(15,216+i*242,'Bright = often',14,2)
        for j,(f,g,o) in enumerate(sets):
            left=145+j*242
            label(left,85,labels[j],17)
            for i,a in enumerate((f,g)):
                avg=a[t-w:t].mean(0)
                tile=Image.fromarray(np.uint8(5+i*17+np.rint(avg*16)),'P')
                tile.putpalette(palette.getpalette())
                im.paste(tile.convert('RGB').resize((210,210),0),(left,118+i*242))
            label(left,331,f'{100*o[t-w:t,0].mean():.1f}% of capacity',15,3)
            label(left,574,f'{100*o[t-w:t,1].mean():.1f}% unlike neighbours',14,4)
        label(16,602,'32 × 32 sites per sheet     /     Seed 1     /     Each frame averages the displayed interval',13,2)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    name='symmetry_drives.gif' if variable else 'symmetry.gif'
    frames[0].save(root/name,save_all=True,append_images=frames[1:],loop=0,optimize=False,
                   duration=[140]*(len(frames)-1)+[1600])


if __name__=='__main__':
    movie(False)
    movie(True)
