"""Whole-sheet live dynamics, seed 1. No control manipulations shown."""
from gates import *
from PIL import Image,ImageDraw
from movies import font


def panel(v,warm=False):
    palette=[[19,39,62],[36,163,170],[255,224,105]] if not warm else [[19,39,62],[182,81,75],[255,199,119]]
    rgb=np.stack([np.interp(v,[0,.5,1],p) for p in zip(*palette)],axis=2)
    return Image.fromarray(rgb.astype('uint8')).resize((192,192),0)


def animate(name,title,labels,sets,rowlabels,frames):
    seq=[]
    for t,w in frames:
        im=Image.new('RGB',(812,112+218*len(sets)),'#091526')
        d=ImageDraw.Draw(im)
        def txt(x,y,s,size=16,c='#ebf5f9'):d.text((x,y),s,font=font(size),fill=c)
        txt(15,9,title,21)
        txt(591,12,f'Steps {t-w+1}–{t}',16,'#ffdb61')
        for j,label in enumerate(labels):txt(163+216*j,49,label)
        for i,row in enumerate(sets):
            y=77+i*218
            for q,line in enumerate(rowlabels[i].split('|')):txt(12,y+62+24*q,line,16,'#90d5d9')
            for j,data in enumerate(row):
                v=data[t-w:t].mean(0)
                im.paste(panel(v,name=='gate' and i==1),(163+216*j,y))
                txt(164+216*j,y+193,f'Mean   {v.mean():.3f}',14)
        txt(15,im.height-26,'Whole 32 × 32 sheets     /     Dark = 0      •      Bright = 1      /      Supply is identical at every site',15)
        seq.append(im.quantize(128,dither=Image.Dither.NONE))
    seq[0].save(root/(name+'.gif'),save_all=True,append_images=seq[1:],loop=0,optimize=False,
                duration=[115]*(len(seq)-1)+[1800])


if __name__=='__main__':
    data=[]
    for g,l in [('binary','isolated'),('binary','standard'),('limit','isolated')]:
        cap=[]
        run_gate('steady',g,l,[1],cap)
        data.append(np.array(cap))
    animate('gate','Steady surplus    /    Who turns down power?',
            ['On/off alone','On/off linked','Limited intake alone'],
            [[a[:,0] for a in data],[a[:,2]/1.35 for a in data]],
            ['Switching|rate','Fraction|refused'],[(i,1) for i in range(1,33)]+[(i,12) for i in range(48,721,24)])
    rows=[]
    for drive,rule in zip(drives,[90,50,70]):
        row=[]
        for r,l in [(70,'standard'),(rule,'weak'),(rule,'isolated')]:
            cap=[]
            run(drive,r,l,seeds=[1],capture=cap)
            row.append(np.array(cap)[:,0])
        rows.append(row)
    animate('uniform','Switching under three uniform challenges',
            ['Original linked','Best linked','Same rule alone'],rows,
            ['Steady|Best loss 90%','Alternating|Best loss 50%','Broadband|Best loss 70%'],[(i,12) for i in range(12,721,12)])
