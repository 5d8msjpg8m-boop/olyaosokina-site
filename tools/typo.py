import re
NB=' '
SHORT=r'(?:[а-яёА-ЯЁ]{1,2}|для|без|под|над|при|про|что|как|это|все|всё)'
def _fix(t, ws):
    for _ in range(2):
        t=re.sub(r'(?<![а-яёА-ЯЁa-zA-Z0-9\-])('+SHORT+')'+ws+r'+(?=[^\s<`"\'])', lambda m:m.group(1)+NB, t)
    t=re.sub(ws+r'+(—|–)(?=\s)', lambda m:NB+m.group(1), t)
    t=re.sub(r'(\d)'+ws+r'+(?=[а-яёА-ЯЁ%])', lambda m:m.group(1)+NB, t)
    return t
def typograph(s):
    b=s.find('<body'); head,rest=s[:b],s[b:]
    pat=re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)',re.S)
    out=[]
    for p in pat.split(rest):
        if p.startswith('<script'): out.append(_fix(p,'[ ]'))
        elif p.startswith('<'): out.append(p)
        else: out.append(_fix(p,r'[ \t\r\n]'))
    return head+''.join(out)
