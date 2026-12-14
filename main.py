import os;p,=os.listdir('/input');t=open('/input/'+p).read().split()[1:];f=open(f'/output/{p[:-2]}out','w')
while t:
 r,w=map(int,t[:2]);w+=1;g='#'.join(t[2:2+r])+'#'*w;t=t[r+2:];q=v={g.find('S')};e=g.find('E');d=0
 while q and e not in q:d+=1;q={n for x in q for y in(1,-1,w,-w)if g[n:=x+y]>'#'}-v;v|=q
 print(d*(e in q)or-1,file=f)