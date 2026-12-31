"""Full field, stored heat and interior threshold crossings, at the same scale per row."""
from gallery import canvas, save, color, Image, white, teal, dim, gold
from rim import prepare, advance, inside, np
from rim_extra import setup


def movie(power,transfer=False):
    a=setup(.1)[[0,3,4,5]] if transfer else prepare(.1)[[0,1,2,-1]]
    titles=['Intact rim','Rim erased','Heat only','Heat removed'] if transfer else ['Intact rim','Shifted side','Scattered  /  seed 0','Unwritten']
    peak=np.zeros((4,20,20))
    start=0 if transfer else -200
    ticks=([0]*7 if transfer else list(range(start,0,10)))+list(range(0,51))+list(range(55,101,5))+list(range(110,321,10))
    prev=start
    for t in ticks:
        if t!=prev:
            advance(a,power if 0<=prev<20 else .52,(t-prev)/10,.1,peak=peak if prev>=0 else None)
        prev=t
        base,d,label=canvas(888,586)
        label(18,10,'238    /    '+('Moving the heat field' if transfer else 'Does a closed rim protect the interior?'),23)
        label(680,13,f'Pulse   {power:.2f}',19,gold)
        phase='Redistribution' if t<0 else 'Uniform pulse' if t<20 else 'Recovery'
        label(18,46,f'{phase}     t = {t/10:+.1f}',17,teal)
        label(400,46,'Pulse starts at 0 and ends at 2',16,dim)
        for i,name in enumerate(titles):
            left=16+218*i
            label(left,79,name,17)
            for top,z in [(109,a[i,0]),(325,a[i,2]/.5)]:
                base.paste(Image.fromarray(color(z)).resize((200,200),0),(left,top))
            # Outline the measured region just outside the five central rows and columns.
            d.rectangle((left+79,188,left+130,239),outline=white)
            n=(peak[i,inside]>.5).sum()
            label(left+76,545,f'{n:2d} / 25',19,gold)
            base.paste(Image.fromarray(color((peak[i,inside]>.5).reshape(5,5))).resize((45,45),0),(left+10,534))
        label(21,112,'Activity  0–1',13,white)
        label(21,328,'Heat  0–0.5',13,white)
        yield base


if __name__=='__main__':
    save('rim',movie(.72),80)
    save('rim-strong',movie(.84),65)
    save('rim-heat',movie(.72,True),80)
