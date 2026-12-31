"""One panel per complete sheet. A frame represents 16 consecutive decisions."""
import numpy as np
from PIL import Image,ImageDraw
from movies import font,root


def film(family,title,legend,maxk):
    modes=['self','blind','random']
    data=[np.fromfile('/tmp/wire_'+family+'_'+m,np.uint8).reshape(128,32,32,2) for m in modes]
    palette=Image.new('P',(1,1))
    colors=[(10,23,39),(238,246,251),(153,184,204),(255,212,105),(89,217,201)]
    for target in [(255,213,101),(66,216,199)]:
        colors.extend([tuple(round(a+(b-a)*t/16) for a,b in zip((22,44,68),target)) for t in range(17)])
    palette.putpalette([v for c in colors for v in c]+[0]*(768-len(colors)*3))
    frames=[]
    for t in range(128):
        im=Image.new('RGB',(793,568),colors[0])
        draw=ImageDraw.Draw(im)
        def label(x,y,msg,n=16,c=1):draw.text((x,y),msg,font=font(n),fill=colors[c])
        label(18,9,title,22)
        label(560,13,f'Steps {t*16+1}–{16*(t+1)}',17,2)
        for i,s in enumerate(['Steady 1.35','Surplus 1.55','Broadband','Return to 1.35']):
            label(15+195*i,46,s,17,3 if t//32==i else 2)
        for j,s in enumerate(['Change if unhappy','Blind changes','Fixed random']):
            x=138+220*j
            label(x,82,s,16)
            for i,cap in enumerate([16,maxk]):
                a=data[j][t,:,:,i]
                tile=Image.fromarray(np.uint8(5+i*17+np.rint(a.astype(float)*16/cap)),'P')
                tile.putpalette(palette.getpalette())
                im.paste(tile.convert('RGB').resize((192,192),0),(x,110+235*i))
                if i==0:label(x,307,f'{a.mean()*100/16:.1f}% switching',15,3)
        label(13,173,'Switching',16,3)
        label(13,198,'0 to 100%',14,2)
        label(13,403,'Setting',16,4)
        label(13,428,legend,14,2)
        label(15,544,'Whole sheets   /   Seed 1   /   Bright = high   /   Each frame shows 16 steps',14,2)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    frames[0].save(root/('wire_'+family+'.gif'),save_all=True,append_images=frames[1:],loop=0,
                   duration=[130 if i%32!=31 else 850 for i in range(128)],optimize=False)


if __name__=='__main__':
    film('resistance','Varying coupling conductance','0.02 to 0.24',8)
    film('admission','Varying the intake threshold','1.7 to 2.5',8)
    film('refractory','Varying the rest after a switch','0 to 4 steps',4)
