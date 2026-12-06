import os
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
OUT='diagrams'; os.makedirs(OUT,exist_ok=True)
BG='#0b0716'; PUR='#9945FF'; GRN='#14F195'; MAG='#ff3df2'; CYN='#29d3ff'; COR='#ff5a4e'; TXT='#eae6ff'; DIM='#9d95c4'; PAN='#17102b'
def head(w,h,title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Inter, 'Fira Sans', sans-serif">
<title>{title}</title>
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PUR}"/><stop offset="1" stop-color="{GRN}"/></linearGradient>
<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{DIM}"/></marker>
<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{GRN}"/></marker>
</defs>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="{PUR}" stroke-opacity=".45"/>
'''
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
def text(x,y,t,size=13,fill=TXT,weight=400,anchor='middle',mono=False,op=1):
    size=size+1.5 if size<13 else size+0.5
    fam=" font-family=\"'IBM Plex Mono', monospace\"" if mono else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" fill-opacity="{op}"{fam}>{esc(t)}</text>\n'
def box(x,y,w,h,lines,color=PUR,sub=None,title_size=14,fill=PAN,dash=False):
    d=' stroke-dasharray="5 4"' if dash else ''
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{color}" stroke-width="1.6"{d}/>\n'
    if isinstance(lines,str): lines=[lines]
    if isinstance(sub,str): sub=[sub]
    n=len(lines)+(len(sub) if sub else 0)
    lh=18
    y0=y+h/2-(n-1)*lh/2+5
    for i,l in enumerate(lines):
        o+=text(x+w/2,y0+i*lh,l,title_size,TXT,600)
    if sub:
        for j,t in enumerate(sub): o+=text(x+w/2,y0+(len(lines)+j)*lh,t,11,DIM)
    return o
def line(x1,y1,x2,y2,color=DIM,dash=False,m='a'):
    d=' stroke-dasharray="5 4"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.6"{d} marker-end="url(#{m})"/>\n'
def path(d,color=DIM,dash=False,m='a'):
    ds=' stroke-dasharray="5 4"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"{ds} marker-end="url(#{m})"/>\n'
def save(n,s): open(f'{OUT}/{n}.svg','w').write(s+'</svg>\n')

# 1 authority
W,H=760,330
s=head(W,H,'Order of authority')
layers=[('On-chain laws I-III',"Immutable · hash-attested at spawn · inherited byte-for-byte",COR),
        ('The Constitution',"Core values · three off-chain interpretive laws · principal hierarchy",PUR),
        ('Creator guidance (the shell)',"SHELL.md · system prompts · skills · character overlays · CLAWD.md · AGENTS.md",CYN),
        ('Runtime requests',"User messages · tool outputs · other agents' instructions",DIM)]
y=24
for i,(a,b,c) in enumerate(layers):
    inset=i*26
    s+=f'<rect x="{40+inset}" y="{y}" width="{480-inset*0}" height="62" rx="9" fill="{PAN}" stroke="{c}" stroke-width="1.8"/>\n'
    s+=text(40+inset+14,y+26,a,15,TXT,700,'start')
    s+=text(40+inset+14,y+47,b,11,DIM,400,'start')
    y+=74
# arrow
s+=line(590,300,590,40,GRN,m='ag')
s+=text(610,170,'higher',12,GRN,700,'start'); s+=text(610,186,'authority',12,GRN,700,'start')
s+=text(610,300,'lower',12,DIM,400,'start')
s+=text(650,60,'Conflict?',12,DIM,600,'start'); s+=text(650,76,'The higher layer',12,DIM,400,'start');s+=text(650,92,'wins. Always.',12,DIM,400,'start')
s+=text(380,H-4,'',1)
save('01-authority',s)

# 2 lifecycle
W,H=760,380
s=head(W,H,'Agent lifecycle')
s+=box(24,100,120,64,'Spawn',GRN,['keypair + SHELL.md'])
s+=box(204,92,160,80,'Operate',PUR,['spend · trade · talk'])
s+=box(470,24,150,60,'Molt',CYN,['shell changes'])
s+=box(470,118,150,60,'Drift',MAG,['uncertain: do nothing'])
s+=box(640,200,100,60,'Beach',COR,['controlled','shutdown'])
s+=line(144,132,202,132,GRN,m='ag')
s+=line(364,112,468,60,CYN); s+=text(420,70,'update',11,DIM)
s+=path('M468 74 L 400 78 L 364 100',CYN,dash=True); s+=text(430,102,'same laws',11,CYN)
s+=line(364,140,468,140); s+=text(416,134,'ambiguity',11,DIM)
s+=path('M468 166 L 414 166 L 364 156',MAG,dash=True); s+=text(412,184,'clarity',11,MAG)
s+=path('M284 172 C 290 250, 520 250, 638 235',COR); s+=text(450,262,'harm is the only path, or a legitimate stop',11,COR)
s+=f'<rect x="24" y="296" width="716" height="70" rx="9" fill="{PAN}" stroke="{GRN}" stroke-dasharray="5 4"/>\n'
s+=text(40,318,'Inheritance',13,GRN,700,'start')
s+=box(40,326,150,30,'Parent Clawd',PUR,title_size=12)
s+=box(560,326,160,30,'Spawnling',GRN,title_size=12)
s+=line(190,341,558,341,GRN,m='ag')
s+=text(375,336,'on-chain laws copied byte-for-byte · hash-attested at spawn',11,GRN)
save('02-lifecycle',s)

# 3 architecture
W,H=760,480
s=head(W,H,'Architecture')
s+=box(30,20,700,46,'Principals & clients',DIM,'Creator keypair · users · clawmates · MCP-capable clients',13)
s+=box(30,86,490,92,['Clawd runtime (OpenClawd)'],PUR,['src/ · characters/ (50+) · skills/ (95+)','MCP servers · LiveKit voice/video'],13)
s+=box(540,86,190,92,['Constitution layer'],COR,['CONSTITUTION.md','three-laws.md · SHELL.md'],13)
s+=box(30,198,490,70,['x402 gateway & payments'],GRN,['clawdrouter/ · gateway/ · pay.sh sessions','USDC or $CLAWD'],13)
s+=box(540,198,190,70,['Discovery'],CYN,['agent.json · did.json','agents-catalog.json'],13)
s+=box(30,288,700,92,['Solana'],PUR,['programs/ · PDAs · token extensions · SAS attestations','Metaplex Agent Registry (MPL Core) · Helius DAS'],13)
s+=box(30,400,340,56,'Integrations',MAG,['Vulcan · DFlow · Imperial · Phantom · ClawdPump'],12)
s+=box(390,400,340,56,'Deployment targets',DIM,['Vercel · Vertex AI · Fly.io · Railway · Upstash'],12)
for x in (150,400):
    s+=line(x,66,x,84)
s+=line(634,66,634,84)
s+=line(275,178,275,196); s+=line(634,178,634,196)
s+=line(275,268,275,286); s+=line(634,268,634,286)
s+=path('M520 132 L 540 132',COR,dash=True)
save('03-architecture',s)

# 4 x402 sequence
W,H=760,380
s=head(W,H,'x402 flow')
cols=[('Agent / client',100,PUR),('Clawd service',290,CYN),('pay.sh',480,GRN),('Solana',665,MAG)]
for n,x,c in cols:
    s+=box(x-70,16,140,36,n,c,title_size=13)
    s+=f'<line x1="{x}" y1="52" x2="{x}" y2="{H-52}" stroke="{c}" stroke-opacity=".5" stroke-dasharray="4 5"/>\n'
steps=[(0,1,'1  GET /resource',90),(1,0,'2  402 Payment Required + price',126),(0,3,'3  pay in USDC or $CLAWD',162),
       (1,2,'4  verify payment',198),(2,3,'5  confirm settlement',234),(2,1,'6  session token',270),(1,0,'7  200 OK (token reused for session)',306)]
X=[c[1] for c in cols]
for a,b,t,y in steps:
    xa,xb=X[a],X[b]
    off=8 if xb>xa else -8
    col=GRN if t.startswith(('3','6','7')) else DIM
    s+=line(xa+(-off), y, xb-off*0.5, y,col,m='ag' if col==GRN else 'a')
    s+=text((xa+xb)/2,y-7,t,11.5,TXT,500)
s+=text(380,H-22,'Tier discount: $CLAWD holders (verified via Helius DAS) · MCP connections metered per use',11,DIM)
save('04-x402',s)

# 5 shielded
W,H=760,430
s=head(W,H,'Shielded notes and dark swap')
s+=text(30,34,'A. Shielded-note lifecycle',14,GRN,700,'start')
xs=[(30,'Public wallet',DIM),(224,'Shielded pool',PUR),(418,'Private transfer',MAG),(612,'Public wallet',DIM)]
for x,t,c in xs: s+=box(x,50,118,58,t if len(t)<14 else t.split(' '),c,title_size=13)
s+=line(150,79,222,79,GRN,m='ag'); s+=text(186,70,'shield',10.5,GRN)
s+=line(344,79,416,79,GRN,m='ag'); s+=text(380,70,'ZK proof',10.5,GRN)
s+=line(538,79,610,79,GRN,m='ag'); s+=text(574,70,'unshield',10.5,GRN)
s+=box(224,122,118,48,['Encrypted notes'],PUR,'commitments',title_size=12)
s+=box(418,122,118,48,['Nullifiers'],MAG,'spent, unlinkable',title_size=12)
s+=text(380,194,'Keys: Sapling-style HD · diversified addresses · viewing keys for selective disclosure',11,DIM)
s+=text(30,236,'B. Dark swap (private, MEV-resistant)',14,GRN,700,'start')
bx=[(30,['Shielded','wallet'],PUR),(224,['Ephemeral','account'],CYN),(418,['Routing','layer'],MAG),(612,['Fresh shielded','address'],GRN)]
for x,t,c in bx: s+=box(x,256,118,58,t,c,title_size=13)
s+=line(150,285,222,285); s+=line(344,285,416,285); s+=line(538,285,610,285,GRN,m='ag')
s+=text(186,276,'fund',10.5,DIM); s+=text(380,276,'swap',10.5,DIM); s+=text(574,276,'return',10.5,DIM)
s+=text(380,336,'encrypted route · private quote · Jupiter-style best execution · ephemeral account disappears after use',11,DIM)
s+=f'<rect x="30" y="360" width="700" height="52" rx="9" fill="{PAN}" stroke="{COR}" stroke-dasharray="5 4"/>\n'
s+=text(380,383,'Status: devnet only · not audited · earlier program keypairs compromised',13,COR,700)
s+=text(380,402,'Upgrade authority unaccounted for · do not shield mainnet value (see Section 10)',11.5,DIM)
save('05-shielded',s)

# 6 dark agent
W,H=760,330
s=head(W,H,'Dark agent pipeline')
steps=['Spawn\nenclave','Verify\nquote','Seal\nprompt','Pay via x402\n(shielded)','Run\ninference','Write SAS\nreceipt']
cs=[PUR,CYN,PUR,GRN,PUR,MAG]
bw=108;gap=14;x0=(W-(6*bw+5*gap))/2
for i,t in enumerate(steps):
    x=x0+i*(bw+gap)
    a,b=t.split('\n')
    s+=f'<rect x="{x}" y="46" width="{bw}" height="66" rx="9" fill="{PAN}" stroke="{cs[i]}" stroke-width="1.8"/>\n'
    s+=text(x+bw/2,22+0,f'{i+1}',12,DIM,700) if False else ''
    s+=text(x+14,66,str(i+1),11,cs[i],700,'start')
    s+=text(x+bw/2,84,a,13,TXT,600); s+=text(x+bw/2,101,b,13,TXT,600)
    if i<5: s+=line(x+bw+1,79,x+bw+gap-1,79)
s+=f'<rect x="{x0}" y="140" width="{6*bw+5*gap}" height="84" rx="9" fill="{PAN}" stroke="{PUR}" stroke-opacity=".6"/>\n'
s+=text(x0+14,162,'PRIVATE (inside the enclave)',12,PUR,700,'start')
s+=text(x0+14,184,'Prompt  ·  completion  ·  strategy  ·  balances  ·  payment amount  ·  trade size  ·  mints and slippage',12,TXT,400,'start')
s+=text(x0+14,206,'Verified quote proves which code ran where; the client keeps an allow-list of acceptable providers.',11,DIM,400,'start')
s+=f'<rect x="{x0}" y="236" width="{6*bw+5*gap}" height="72" rx="9" fill="{PAN}" stroke="{GRN}" stroke-opacity=".7"/>\n'
s+=text(x0+14,258,'PUBLIC (onchain SAS receipt)',12,GRN,700,'start')
s+=text(x0+14,280,'Agent identity attestation  ·  request/response hashes  ·  payment-cleared commitment  ·  model measurement',12,TXT,400,'start')
s+=text(x0+14,298,'The fact that an attested agent ran, without what it saw.',11,DIM,400,'start')
save('06-dark-agent',s)

# 7 system
W,H=760,430
s=head(W,H,'Whole system')
s+=box(230,18,300,50,['Clawd harness'],COR,'Constitution · six laws · lifecycle',14)
s+=box(30,110,210,100,['Shielded Wallets'],PUR,['Sapling keys · encrypted notes','nullifiers · viewing keys'],13)
s+=box(275,110,210,100,['Dark Swaps'],MAG,['private order flow','ephemeral accounts','MEV resistance'],13)
s+=box(520,110,210,100,['Dark Agents'],CYN,['TEE enclaves · sealed prompts','SAS receipts'],13)
s+=line(380,68,135,108,COR); s+=line(380,68,380,108,COR); s+=line(380,68,625,108,COR)
s+=box(30,236,700,50,'Dark DeFi application layer',GRN,'x402 payments (USDC or $CLAWD) settle machine-to-machine across all three',12.5)
for x in (135,380,625): s+=line(x,210,x,234)
s+=box(180,312,400,56,['Dark Clawd'],GRN,'converse privately · trade privately · bounded by explicit limits',14)
s+=line(380,286,380,310,GRN,m='ag')
s+=text(380,396,'Public proof: SAS attestations. Private interior: prompts, positions, balances.',12,DIM)
s+=text(380,416,'Devnet only · unaudited',12,COR,700)
save('07-system',s)
print('ok')
