import json,sys
s=open(sys.argv[1]).read();d=json.loads(s[s.index('{'):]);n=set()
def w(o):
    if isinstance(o,dict):
        if o.get('severity') in('error','warning') and 'nested' not in str(o.get('code')) and 'dense' not in str(o.get('code')): n.add((o['severity'],o.get('code'),str(o.get('message'))[:110],str(o.get('selector')),str(o.get('time'))))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d); [print(x) for x in sorted(n)]; print('ralat:',sum(x[0]=='error' for x in n))
