from wire import *
if __name__=='__main__':
    for n in [32,64]:
        inputs(n)
        with open('wire_extra'+str(n)+'.csv','w') as f:
            subprocess.run(['/tmp/wire_sim',str(n),'2','1','3'],stdout=f,check=True)
