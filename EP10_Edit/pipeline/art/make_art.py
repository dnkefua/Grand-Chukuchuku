from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
WHITE=(255,255,255); YEL=(255,200,20)
def txt(d,xy,s,size,fill,anchor='mt',stroke=9):
    f=ImageFont.truetype(F,size); d.text(xy,s,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0))
def fit(s,maxw,size):
    while ImageFont.truetype(F,size).getlength(s)>maxw: size-=2
    return size
def grade(im):
    im=ImageEnhance.Brightness(im).enhance(1.25); im=ImageEnhance.Contrast(im).enhance(1.08); return ImageEnhance.Color(im).enhance(1.1)
def vignette(im,top=0.22,bot=0.35):
    W,H=im.size; g=Image.new('L',(1,H))
    for y in range(H):
        a=0
        if y<H*top: a=int(150*(1-y/(H*top)))
        if y>H*(1-bot): a=int(190*((y-H*(1-bot))/(H*bot)))
        g.putpixel((0,y),a)
    g=g.resize((W,H)); black=Image.new('RGB',(W,H),(0,0,0)); return Image.composite(black,im,g)
# YouTube 1280x720
src0=Image.open('yt_src.png').convert('RGB'); w0,h0=src0.size; im=src0.crop((0,int(h0*0.08),int(w0*0.92),h0)).resize((1280,720),Image.LANCZOS); im=vignette(grade(im)); d=ImageDraw.Draw(im)
txt(d,(640,22),'GRAND CHUCKUCHUCKU',fit('GRAND CHUCKUCHUCKU',1100,92),WHITE)
txt(d,(640,528),'EP 10',58,YEL,stroke=7)
txt(d,(640,590),'RENT AND LIGHT',fit('RENT AND LIGHT',1150,108),YEL)
im.save('yt_thumb.jpg',quality=92)
# TikTok 1080x1920 from S16 (Zino + lantern)
src=Image.open('tt_src.png').convert('RGB'); W,H=src.size; cw=int(H*9/16); cx=int(W*0.38); x0=max(0,min(W-cw,cx-cw//2))
im=src.crop((x0,0,x0+cw,H)).resize((1080,1920),Image.LANCZOS); im=vignette(grade(im),0.2,0.3); d=ImageDraw.Draw(im)
sz=fit('CHUCKUCHUCKU',960,120); txt(d,(540,100),'GRAND',sz,WHITE)
txt(d,(540,100+int(sz*1.12)),'CHUCKUCHUCKU',sz,WHITE)
txt(d,(540,1500),'EP 10',90,YEL,stroke=8)
txt(d,(540,1610),'RENT AND LIGHT',fit('RENT AND LIGHT',980,120),YEL)
im.save('tt_cover.jpg',quality=92)
