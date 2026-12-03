import json,re
d=json.load(open('/tmp/audit/qthreads.json'))
DATE=re.compile(r'^(\d+\s?(y|mo|w|d|h|m)|\d+ years?|[A-Z][a-z]{2} \d{1,2}(, \d{4})?|Yesterday)$')
def parse(txt):
    L=[l.strip() for l in txt.split('\n')]
    ans=[]; i=0; skip=False
    while i<len(L):
        l=L[i]
        if l.startswith(('Promoted by','Sponsored by')): skip=True
        if l=='Related' or l.startswith('Related'): pass
        if l=='Follow' and i>=2 and L[i-1]=='·' and i+1<len(L):
            author=L[i-2]; j=i+1; date=''; cred=[]
            # collect header bits until body
            while j<len(L) and j<i+8:
                x=L[j]
                if x=='·' or x=='': j+=1; continue
                if DATE.match(x): date=x; j+=1; break
                cred.append(x); j+=1
            body=[]
            while j<len(L) and L[j] not in('Upvote','(more)','… (more)') and not L[j].startswith('… (more)'):
                if L[j] and not L[j].startswith('Originally Answered'): body.append(L[j])
                j+=1
            ups=''
            k=j
            while k<len(L) and k<j+4:
                if L[k]=='Upvote' and k+1<len(L) and L[k+1].isdigit(): ups=L[k+1]
                k+=1
            ans.append(dict(author=author,date=date,cred=' '.join(cred)[:60],text=' '.join(body),ups=ups,promoted=skip))
            skip=False; i=j
        i+=1
    return ans
if __name__=='__main__':
    for u,v in d.items():
        print('==',v['title'][:80])
        for a in parse(v['txt'])[:5]: print('  ',a['author'],'|',a['date'],'|',a['ups'],'|',a['promoted'],'|',a['text'][:90])
