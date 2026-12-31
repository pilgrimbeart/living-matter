"""Highest scoring local rule versus the best uniform sheet and radial replay."""
from movies import *
if __name__=='__main__':
    a=np.load(cache/'power_square_balance_paired.npy')
    b=np.load(cache/'power_square_fixed.npy')
    b[:,0]=2
    b[:,1:]*=np.sqrt(2)
    render('balance','Matching power across the three sheets',
           ['Best uniform setting','Local adjustment','Reassigned changes'],
           [b,a[::2],a[1::2]],True)
