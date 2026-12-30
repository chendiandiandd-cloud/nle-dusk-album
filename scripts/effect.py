"""Evening album. Source frame numbers are at 60 fps."""
import json
from functools import lru_cache
import numpy as np
from PIL import Image, ImageFont, ImageFilter, ImageDraw, ImageEnhance

SIZE = 1280,720
FOCUS = (0.6041, 0.4775, 0.4538, 0.535, 0.3939, 0.6041, 0.4605, 0.49, 0.3323, 0.6445, 0.525, 0.375, 0.4776, 0.4906, 0.525, 0.6481, 0.51, 0.6041, 0.4879, 0.4879, 0.5125, 0.4125, 0.4667, 0.4371, 0.231, 0.4562)


@lru_cache(maxsize=2)
def _layout(path):
    return json.loads((path/'layout.json').read_text(encoding='utf8'))


@lru_cache(maxsize=3)
def _light(path, i):
    with Image.open(path/f'l{i}.png') as im:
        return im.convert('RGBA').resize(SIZE,Image.Resampling.BILINEAR)


def _extent(f, blur):
    for j,group in enumerate(blur):
        for (a,x),(b,y) in zip(group,group[1:]):
            if a<=f<=b:
                p=(f-a)/(b-a)
                q=p*p if j==6 else 1-(1-p)**2 if j==7 else p*p*(3-2*p)
                return round((x+(y-x)*q)*360)
    return 0


def _photo(images, i, size, blur=0):
    im = images[i]
    w,h = size
    scale = max(w/im.width,h/im.height)
    sw,sh = min(im.width,w/scale),min(im.height,h/scale)
    x=(im.width-sw)/2
    y=max(0,min(im.height-sh,FOCUS[i]*im.height-sh/2))
    tile = im.resize(size,Image.Resampling.BILINEAR,box=(x,y,min(im.width,x+sw),min(im.height,y+sh)))
    if blur:
        # A reflected sliding integration avoids dark borders during a fast vertical cut.
        tile=tile.filter(ImageFilter.GaussianBlur(min(2.35,blur*.12)))
        a=np.pad(np.asarray(tile),((blur+1,blur),(0,0),(0,0)),mode='reflect')
        integral=np.cumsum(a,axis=0,dtype=np.int32)
        n=2*blur+1
        tile=Image.fromarray(((integral[n:]-integral[:-n])//n).astype(np.uint8))
    return tile


def _tone(im, profile):
    k=profile['strength']
    x=np.arange(256)/255
    power=2**(profile['exposure']/2.2)
    t=x*power/(1+(power-1)*x*x)
    c=t+4*(profile['contrast']-1)*t*(1-t)*(t-.46)*(.56+1.76*t*(1-t))
    c+=profile['blackLift']*np.minimum(1,x*25)*(1-c)**2
    c-=profile['highlightRoll']*.52*np.clip((c-.51)/.44,0,1)*(1-c)
    tables=[]
    for j in range(3):
        tint=np.interp(x,[.08,.46,.92],[profile[key][j] for key in ('shadowRGB','midRGB','highRGB')])
        tint+=(20,3,-23)[j]*profile['warmth']+(8,-11,8)[j]*profile['tint']
        adjusted=x*255+k*((c-x)*255+tint*np.clip(np.minimum(x*14,(1-x)*10),0,1))
        tables.extend(np.clip(adjusted,0,255).round().astype(int).tolist())
    return ImageEnhance.Color(im.point(tables)).enhance(1+k*(profile['saturation']-1))


@lru_cache(maxsize=32)
def _label(assets, text, size, limit, italic=False):
    font=ImageFont.truetype(str(assets/'font.ttf'),size*2)
    text=str(text).replace('\n',' ')[:180] or ' '
    a,b,c,d=font.getbbox(text)
    m=Image.new('L',(max(1,c-a),max(1,d-b)))
    ImageDraw.Draw(m).text((-a,-b),text,font=font,fill=255)
    if italic:
        m=m.transform((m.width+round(.23*m.height),m.height),Image.Transform.AFFINE,
                      (1,.23,-.23*m.height,0,1,0),Image.Resampling.BICUBIC)
    return m.resize((max(1,min(round(m.width/2),limit)),max(1,round(m.height/2))),Image.Resampling.LANCZOS)


def _type(im, f, words, assets):
    def line(s,x,y,size,width,color,center=False,italic=False):
        mask=_label(assets,s,size,round(1280*width),italic)
        xx=round(1280*x)-(mask.width//2 if center else 0)
        yy=round(720*y)-mask.height//2
        im.paste(color,(xx,yy,xx+mask.width,yy+mask.height),mask)
    if f<4 or 501<=f<=520:
        boxes=[(.301,.411,.405),(.337,.489,.325),(.314,.569,.296)]
        for row,(x,y,w) in zip(words[0 if f<4 else 5].splitlines(),boxes):
            line(row,x,y,35,w,'#f7eee5',italic=True)
    elif 153<=f<=174:
        for row,y,w in zip(words[1].splitlines(),(.33,.406,.445,.484,.523,.562,.601,.64,.679),(.245,.214,.188,.113,.12,.132,.203,.106,.194)):
            line(row,.674,y,17,w,'#e5d1bd')
    elif 330<=f<=346:
        line(words[2],.2655,.3785,61,.239,'#120b09',True)
        line(words[3],.266,.325,14,.086,'#160e0c',True)
        for row,y,w in zip(words[4].splitlines(),(.428,.447,.466),(.17,.154,.118)):
            line(row,.266,y,11,w,'#160e0c',True)


def render(f, images, cfg, assets):
    data=_layout(assets)
    idx=next(i for a,b,i in data['clips'] if a<=f<b)
    profile=next(p for a,b,p in data['grade'] if a<=f<=b)
    blur=_extent(f,data['blur'])
    if f>=819:
        im=Image.new('RGB',SIZE,'#09050b')
        tile=_photo(images,idx,(772,488),blur)
        y,x=np.ogrid[:488,:772]
        d=np.minimum(np.minimum(x,771-x),np.minimum(y,487-y))
        t=np.clip(d/23.,0,1)
        im.paste(tile,(285,115),Image.fromarray((255*t*t*(3-2*t)).astype(np.uint8)))
    else:
        im=_photo(images,idx,SIZE,blur)
        if f<4 or 468<=f<=520:
            im.paste(_photo(images,idx,(635,357)),(323,181))
        if 120<=f<=174:
            tile=ImageEnhance.Contrast(_photo(images,6,(634,356))).enhance(1.1)
            im.paste(Image.blend(tile,Image.new('RGB',tile.size,'#acc9e8'),.043),(105,182))
        if 297<=f<=346:
            im.paste(_photo(images,12,(634,357)),(541,181))
    im=_tone(im,profile)
    i=next((i for a,b,i in data['overlays'] if a<=f<b),None)
    if 4<=f<10:
        i=1
    if 95<=f<100:
        i=9
    if f==119:
        i=10
    if 850<=f<860:
        i=67
    if 175<=f<180:
        i=17
    if 198<=f<200:
        i=19
    if 347<=f<350:
        i=1
    # Blend the light plate only after the colour transform, with the
    # original exposure changes indexed by shot rather than image content.
    if f>=819:
        fade=float(np.interp(f,[819,844,845,847,848,849,858,859,860,861],[1,1,.85,.41,.41,0,0,.25,.25,1]))
        im=Image.blend(Image.new("RGB",SIZE,"#09050b"),im,fade)
    elif i is not None:
        light=_light(assets,i)
        alpha=(.80,.89,.70,.10,.04,.02,1,.29,.96,.90,.74,.81,1,.09,.17,.06,.07,.67,.09,.09,.07,.10,.06,.09,.08,1)[idx]
        if 95<=f<120:
            alpha=1
        if 120<=f<140:
            alpha=.95-(f-120)*.022
        if 468<=f<521:alpha=.70
        if f>=734 and f<779:alpha=.28
        if alpha<1:
            mask=light.getchannel("A").point(lambda x:x*alpha)
        else:mask=light.getchannel("A")
        im.paste(light,(0,0),mask)
        if f>=347 and not 433<=f<=520:
            im=im.point([min(255,round(255*(x/255)**.895+3)) for x in range(256)]*3)
    words=data['words'].copy()
    for j,t in enumerate((cfg.get('words') or [])[:6]):
        if t is not None:
            words[j]=str(t)
    _type(im,f,words,assets)
    return im
