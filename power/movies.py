"""Whole-sheet animations. Colour gives switching fraction within each interval."""
from run import trial,conditions,root,np
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache


@lru_cache(None)
def font(n):
    return ImageFont.truetype('DejaVuSans.ttf',n)


def panels(args,stride):
    batch=[]
    for phase,t,e,f,o,d in trial(*args):
        batch.append((f,o))
        if len(batch)==stride:
            hits,over=np.mean(batch,0)
            rgb=np.array([np.interp(hits,[0,.25,.6,1],p) for p in ([15,21,65,255],[35,108,211,219],[57,139,197,97])]).transpose(1,2,0)
            rgb[(hits==0)&(over>.5)]=[183,65,64]
            if args[3]!='intact':rgb[d]=[150,160,185]
            yield phase,t+1,Image.fromarray(rgb.astype('uint8')).resize((224,224),0),hits.sum()
            batch=[]


def movie(ids,titles,name,heading,stride):
    cases=list(conditions())
    frames=[]
    for group in zip(*(panels(cases[i],stride) for i in ids)):
        im=Image.new('RGB',(1000,386),'#091526')
        draw=ImageDraw.Draw(im)
        def label(x,y,t,n=17,c='#edf5ff'):
            draw.text((x,y),t,font=font(n),fill=c)
        phase,t=group[0][:2]
        label(18,9,heading,22)
        source={'stripe':'Hot strip','noise':'Broadband'}.get(phase,f'Input {phase}')
        label(708,12,f'{source}    /    step {t:03}',18,'#ffdb61')
        for i,(_,_,tile,n) in enumerate(group):
            left=16+248*i
            label(left,48,titles[i],17)
            im.paste(tile,(left,78))
            label(left,310,f'{n:.1f} switches / step',16,'#67dfd1')
        label(16,351,f'{stride}-step averages     |     Blue to yellow = 0 to 1 switch per step     |     Red = overloaded and silent     |     Grey = disabled',15)
        frames.append(im.quantize(128,dither=Image.Dither.NONE))
    frames[0].save(root/(name+'.gif'),save_all=True,append_images=frames[1:],loop=0,
                   duration=[100]*(len(frames)-1)+[1200],optimize=False)


if __name__=='__main__':
    movie([8,9,10,11],['Intact','Holes','Inactive stores','Passive loads'],'shelter','Can inactive material help its neighbours?',4)
    movie([8,11,13,14],['Cutoff','Passive loads','Local bleed, isolated','Local bleed, linked'],'stripe','Can cells handle the surplus themselves?',4)
    movie([3,5,6,7],['Plain, linked','Cutoff, linked','Local bleed, isolated','Local bleed, linked'],'supply','Tracking a changing power budget',12)
