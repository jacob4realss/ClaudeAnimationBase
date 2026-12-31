import pymupdf,sys; from PIL import Image
D=pymupdf.open(sys.argv[1]); a,b=int(sys.argv[3]),int(sys.argv[4]); print(len(D),'pages; raster images:',sum(len(p.get_images()) for p in D))
z=Image.new('RGB',(2400,-(-(b-a)//3)*454),'#888')
for i in range(a,min(b,len(D))):
    m=D[i].get_pixmap(dpi=48); im=Image.frombytes('RGB',(m.width,m.height),m.samples); z.paste(im.resize((796,448)),((i-a)%3*802,(i-a)//3*454))
z.save(sys.argv[2])
