import struct
def read_stl(path):
    data=open(path,'rb').read()
    if data[:5]==b'solid' and b'facet' in data[:400]:
        tris=[];cur=[]
        for line in data.decode(errors='ignore').splitlines():
            p=line.split()
            if p and p[0]=='vertex':
                cur.append(tuple(float(x) for x in p[1:4]))
                if len(cur)==3: tris.append(tuple(cur)); cur=[]
        return tris
    n=struct.unpack('<I',data[80:84])[0]; tris=[]
    for i in range(n):
        o=84+i*50; v=struct.unpack('<12f',data[o:o+48])
        tris.append(((v[3],v[4],v[5]),(v[6],v[7],v[8]),(v[9],v[10],v[11])))
    return tris
def bbox(tris):
    xs=[p[0] for t in tris for p in t]; ys=[p[1] for t in tris for p in t]; zs=[p[2] for t in tris for p in t]
    return min(xs),min(ys),min(zs),max(xs),max(ys),max(zs)
