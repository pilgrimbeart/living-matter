"""Generate hypotheses only. Imports no simulator or results."""
import csv
from pathlib import Path
out=Path(__file__).parent
couplings=[
('Resistive','level differences smooth out','remove level exchange'),
('Capacitive','changes spread and fade','remove the transient exchange'),
('Inductive','stored flow delays equalisation','zero the flow state'),
('Thermal','hot neighbours inhibit activity','isolate the local heat stores'),
('Finite resource','depletion limits nearby activity','isolate the resource stores'),
('Nonlinear conduction','large contrasts spread preferentially','replace the conductance by its low value'),
('Use-dependent links','recently active paths stay conductive','reset the edge traces'),
('Mechanical','damped spatial ringing follows changes','uncouple the springs')]
cells=[
('Hysteresis','switching cycles or latching'),
('Excitation and exhaustion','bursts separated by recovery'),
('Slow positive feedback','persistence of high or low states'),
('Slow negative feedback','adaptation after a change'),
('Non-monotonic response','activity confined to intermediate drive'),
('Competing processes','local dominance of one of two states'),
('Activity-dependent sensitivity','habituation during repeated input'),
('Leaky storage','delayed charging and discharge')]
worlds=[
('Uniform','settling or intrinsic rhythms','persistent spatial differences'),
('Gradient','a response ordered by position','strong variation along equal-drive columns'),
('Periodic','entrainment or filtering','differences between final cycles'),
('Random','irregular drive-following','persistent spatial differences despite common noise'),
('Moving strip','a moving response or short wake','a lasting track after passage'),
('Two disturbances','superposition or interference','a lasting response after both stop'),
('Omission','decay or intrinsic ringing on the missing beat','a selective response at the omitted beat'),
('Deterioration','decline or latching as drive falls','more cycling as drive deteriorates')]
def rows():
    for a,(an,ap,cut) in enumerate(couplings):
        for b,(bn,bp) in enumerate(cells):
            for c,(cn,cp,flag) in enumerate(worlds):
                key=f'{64*a+8*b+c+1:03}'
                yield [key,an,bn,cn,f'Expect {bp}. Under this drive expect {cp}. With neighbours, {ap}.',
                       flag+' beyond matched isolated sites (W), or sustained local rescue (R)',
                       'Common forcing or intrinsic dynamics. Compare isolated sites, then '+cut+'.']
if __name__=='__main__':
    data=list(rows())
    assert len({tuple(r[1:4]) for r in data})==512
    with (out/'predictions.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['id','coupling','cell','environment','expectation','flag','alternative_and_control'])
        w.writerows(data)
    with (out/'MATRIX.md').open('w') as f:
        f.write('# Round 1 · 512 predictions\n\n[All fields as CSV](predictions.csv) · [Operational definitions and thresholds](PROTOCOL.md)\n\n')
        f.write('Each block changes one coupling. Read its expectation together with the cell and drive in each row. For every row we predict no strong gain over isolated sites on the common rescue test. Common input or intrinsic dynamics are the first alternatives. The CSV expands each combination explicitly.\n\n')
        for a,(an,ap,cut) in enumerate(couplings):
            f.write(f'## {a+1}. {an}\n\nExpect {ap}. To challenge that explanation, {cut}.\n\n| ID | Cell | Drive | Expected response | Look for excess over isolation |\n|---|---|---|---|---|\n')
            for key,_,bn,cn,*_ in data[64*a:64*a+64]:
                b=((int(key)-1)//8)%8
                c=(int(key)-1)%8
                f.write(f'| {key} | {bn} | {cn} | {cells[b][1]}, {worlds[c][1]} | {worlds[c][2]} |\n')
            f.write('\n')
