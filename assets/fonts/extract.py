"""Extract the outlines used on the profile into glyphs.json (needs fonttools; run only when a font changes)."""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F=sys.argv[1]
CH=''.join(chr(i) for i in range(32,127))+'’–×₹✓'
out={}
for key,fn in dict(d='Sansita-Black',b='AlegreyaSans-Bold',m='AlegreyaSans-Medium').items():
    f=TTFont(f'{F}/{fn}.ttf');gs=f.getGlyphSet();cm=f.getBestCmap();u=f['head'].unitsPerEm;k=1000/u
    G={}
    for c in CH:
        g=cm.get(ord(c))
        if not g: continue
        p=SVGPathPen(gs,ntos=lambda v:str(round(v)));gs[g].draw(TransformPen(p,(k,0,0,-k,0,0)))
        G[c]=[round(gs[g].width*k),p.getCommands()]
    # pair kerning from GPOS
    K={}
    name={cm[ord(c)]:c for c in CH if ord(c) in cm}
    gp=f['GPOS'].table if 'GPOS' in f else None
    if gp:
        idx={i for r in gp.FeatureList.FeatureRecord if r.FeatureTag=='kern' for i in r.Feature.LookupListIndex}
        for i in sorted(idx):
            for st in gp.LookupList.Lookup[i].SubTable:
                if st.LookupType==9: st=st.ExtSubTable
                if st.LookupType!=2: continue
                cov=st.Coverage.glyphs
                if st.Format==1:
                    for g1,ps in zip(cov,st.PairSet):
                        for r in ps.PairValueRecord:
                            if g1 in name and r.SecondGlyph in name and r.Value1: K.setdefault(name[g1]+name[r.SecondGlyph],round((r.Value1.XAdvance or 0)*k))
                else:
                    for g1 in cov:
                        if g1 not in name: continue
                        row=st.Class1Record[st.ClassDef1.classDefs.get(g1,0)].Class2Record
                        for g2,c2 in name.items():
                            v=row[st.ClassDef2.classDefs.get(g2,0)].Value1
                            if v and getattr(v,'XAdvance',0): K.setdefault(name[g1]+c2,round(v.XAdvance*k))
    out[key]={'g':G,'k':{a:b for a,b in K.items() if b}}
    print(key,len(G),len(out[key]["k"]),ascii([c for c in CH if c not in G]))
json.dump(out,open('assets/glyphs.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
