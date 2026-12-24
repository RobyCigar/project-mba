import sys,re,pathlib
p=pathlib.Path(sys.argv[1]); files=sorted(p.glob('*.md')); bad=[]
for f in files:
    t=f.read_text(encoding='utf-8'); n=len(t.split())
    body=re.sub(r'```.*?```','',t,flags=re.S)
    h1=len(re.findall(r'^# ',body,re.M))
    iss=[]
    if h1!=1: iss.append('h1=%d'%h1)
    if t.count('```')%2: iss.append('fence')
    if re.search(r'\$\$|^####|<(br|sub|sup|div)\b',body,re.M): iss.append('markup')
    if re.fullmatch(r'bab-\d\d\.md',f.name):
        nums=[int(x) for x in re.findall(r'^## \d+\.(\d+) ',body,re.M)]
        if nums!=list(range(1,len(nums)+1)): iss.append('nomor %s'%nums)
        if n<6000 or n>8000: iss.append('wc=%d'%n)
        for h in ['Tujuan Belajar','Soal Latihan','Rangkuman','Glosarium','Bacaan Lanjutan','Tugas Lapangan']:
            if h not in t: iss.append('tanpa '+h)
    elif 'bab-' in f.name and not 700<=n<=1500: iss.append('wc=%d'%n)
    if iss: bad.append((f.name,iss))
print(len(files),'file;',bad or 'semua ok')
