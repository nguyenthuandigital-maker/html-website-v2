"""AWPS: bộ kiểm tự động gói HTML (chỉ đọc tệp, thư viện chuẩn Python).

Cách dùng:  python -I tests/check_package.py <thu-muc-goi> [--brief <brief.md>]
Mức rủi ro: L1 (chỉ đọc tệp cục bộ, không mạng, không ghi). Chạy trong môi trường được cổng cho phép.
Mã mục khớp tests/QA-CHECKLIST.md. In bảng PASS/FAIL/N/A, mã thoát 1 nếu có FAIL NT hoặc C.
"""
import os, re, sys, json
from html.parser import HTMLParser

SEV = {"Q01":"NT","Q02":"NT","Q03":"NT","Q04":"NT","Q05":"NT","Q06":"NT","Q11":"C","Q12":"C","Q13":"C",
       "Q14":"C","Q15":"C","Q16":"C","Q17":"P","Q18":"C","Q19":"C","Q20":"C","Q21":"C","Q22":"C",
       "Q23":"C","Q24":"C","Q25":"C","Q07a":"NT","Q26c":"P","Q31":"C"}
CORE_RE = re.compile(r"<!--\s*CORE:(\S+)\s+v(\d+)\s*-->(.*?)<!--\s*/CORE:\1\s*-->", re.S)
ALLOWED_HOSTS = ("fonts.googleapis.com", "fonts.gstatic.com", "zalo.me")
NAME_OK = re.compile(r"^[a-z0-9][a-z0-9.-]*$")

class Page(HTMLParser):
    def __init__(s):
        super().__init__(); s.tags=[]; s.h1=0; s.title=""; s.in_title=False; s.meta={}; s.imgs=[]
        s.links=[]; s.in_main=0; s.main_imgs=[]; s.regions=[]; s.lang=None; s.labels_for=set(); s.inputs=[]; s.text=[]; s.in_skip=False; s.in_tel=0; s.phones_bare=[]
    def handle_starttag(s, t, a):
        a=dict(a); s.tags.append(t)
        if t=="html": s.lang=a.get("lang")
        if t=="h1": s.h1+=1
        if t=="title": s.in_title=True
        if t=="meta":
            if a.get("name"): s.meta[a["name"].lower()]=a.get("content","")
            if "charset" in a: s.meta["charset"]=a["charset"]
        if t=="main": s.in_main+=1
        if t=="img":
            s.imgs.append(a)
            if s.in_main: s.main_imgs.append(a)
        for k in ("href","src"):
            if a.get(k) and not (t=="link" and a.get("rel","") in ("canonical","alternate")): s.links.append((t,a[k]))
        if "data-region" in a: s.regions.append(a["data-region"])
        if t=="label" and a.get("for"): s.labels_for.add(a["for"])
        if t in ("input","textarea","select") and a.get("type") not in ("hidden","submit","button"): s.inputs.append(a)
        if t in ("script","style"): s.in_skip=True
        if t=="a" and re.match(r"(tel:|https?://zalo.me/)",a.get("href","")): s.in_tel+=1
    def handle_endtag(s, t):
        if t=="title": s.in_title=False
        if t=="main": s.in_main-=1
        if t in ("script","style"): s.in_skip=False
        if t=="a" and s.in_tel: s.in_tel-=1
    def handle_data(s, d):
        if s.in_title: s.title+=d
        elif not s.in_skip:
            s.text.append(d)
            if not s.in_tel:
                s.phones_bare+=re.findall(r"\b0\d{2,3}[ .]?\d{3}[ .]?\d{3,4}\b",d)

def lum(h):
    h=h.lstrip("#"); h="".join(c*2 for c in h) if len(h)==3 else h
    r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def contrast(a,b):
    l1,l2=sorted((lum(a),lum(b)),reverse=True); return (l1+0.05)/(l2+0.05)

CORE_GROUP_MAP = {
    "footer": "global-layout", "header": "global-layout",
    "seo-article": "content", "product-content": "content",
    "latest-articles": "section",
}

SLOT_RE = re.compile(r"<!--\s*SLOT:(\S+)\s*-->.*?<!--\s*/SLOT:\1\s*-->", re.S)

def _core_lib():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library", "core")

def _all_registered_ids():
    """Đọc REGISTRY.md lấy danh sách Core ID đã đăng ký."""
    reg = os.path.join(_core_lib(), "REGISTRY.md")
    if not os.path.isfile(reg): return set()
    ids = set()
    for line in open(reg, encoding="utf-8"):
        m = re.match(r"\|\s*`(\S+)`\s*\|", line)
        if m: ids.add(m.group(1))
    return ids

def find_core_source(core_id):
    """Tìm source.html của Core trong library/core/. Trả None nếu chưa có."""
    lib = _core_lib()
    group = CORE_GROUP_MAP.get(core_id)
    if group:
        path = os.path.join(lib, group, core_id, "source.html")
        if os.path.isfile(path): return path
    # fallback: tìm trong mọi thư mục con
    for d, _, fs in os.walk(lib):
        if os.path.basename(d) == core_id and "source.html" in fs:
            return os.path.join(d, "source.html")
    return None

def _strip_slots(html):
    """Xóa nội dung bên trong <!-- SLOT:xxx -->...<!-- /SLOT:xxx --> chỉ giữ marker,
    để so cấu trúc Core mà bỏ qua dữ liệu riêng từng site (SĐT, địa chỉ...)."""
    return SLOT_RE.sub(lambda m: f"<!-- SLOT:{m.group(1)} --><!-- /SLOT:{m.group(1)} -->", html)

def check_core_blocks(root, htmls, put):
    """Q31: so khớp từng khối CORE trên trang với bản gốc.
    - Lỗ hổng 1 (typo Core ID): FAIL nếu ID không có trong REGISTRY.md
    - Lỗ hổng 3 (quên "Dùng ở"): cảnh báo nếu trang dùng Core mà REGISTRY.md không liệt kê
    - Lỗ hổng 4 (dữ liệu riêng site): dùng <!-- SLOT:xxx --> đánh dấu vùng dữ liệu riêng,
      so cấu trúc sau khi strip slot — dữ liệu khác nhau không gây FAIL
    """
    registered = _all_registered_ids()
    found_any = False
    pages_using_core = {}  # core_id -> [file, ...]
    for f in htmls:
        raw = open(os.path.join(root, f), encoding="utf-8").read()
        for m in CORE_RE.finditer(raw):
            found_any = True
            cid, ver, body = m.group(1), m.group(2), m.group(3)
            pages_using_core.setdefault(cid, []).append(f)
            # Lỗ hổng 1: Core ID gõ nhầm → FAIL thay vì im lặng
            if registered and cid not in registered:
                put("Q31", False, f"{f}: CORE:{cid} không có trong REGISTRY.md — có thể gõ nhầm ID?")
                continue
            src_path = find_core_source(cid)
            if not src_path:
                put("Q31", True, f"{f}: CORE:{cid} v{ver} — chưa có source.html gốc (NOT_BUILT), bỏ qua")
                continue
            src_raw = open(src_path, encoding="utf-8").read().strip()
            page_body = body.strip()
            # Lỗ hổng 4: so cấu trúc (strip slot) thay vì so nguyên văn
            src_cmp = _strip_slots(src_raw)
            page_cmp = _strip_slots(page_body)
            if src_cmp != page_cmp:
                put("Q31", False, f"{f}: CORE:{cid} v{ver} cấu trúc lệch bản gốc {src_path}")
            else:
                put("Q31", True, f"{f}: CORE:{cid} v{ver} khớp cấu trúc")
    if not found_any:
        put("Q31", True, "không có khối CORE nào trên trang (N/A)")
    # Lỗ hổng 3: cảnh báo trang dùng Core mà có thể chưa ghi trong "Dùng ở"
    if pages_using_core:
        reg_path = os.path.join(_core_lib(), "REGISTRY.md")
        reg_text = open(reg_path, encoding="utf-8").read() if os.path.isfile(reg_path) else ""
        for cid, flist in pages_using_core.items():
            for f in flist:
                if f not in reg_text:
                    put("Q31", True, f"CẢNH BÁO: {f} dùng CORE:{cid} nhưng có thể chưa ghi trong REGISTRY.md 'Dùng ở'")

def main():
    root=sys.argv[1]; brief=None
    if "--brief" in sys.argv: brief=open(sys.argv[sys.argv.index("--brief")+1],encoding="utf-8").read()
    res={}
    def put(k,ok,ev):
        prev=res.get(k)
        if prev and prev[0]=="FAIL": return
        res[k]=("PASS" if ok else "FAIL", ev)
    files=[]
    for d,dirs,fs in os.walk(root):
        for n in dirs+fs:
            rel=os.path.relpath(os.path.join(d,n),root)
            if n.startswith(".") or n=="vercel.json": put("Q03",False,rel)
        files+= [os.path.relpath(os.path.join(d,f),root) for f in fs]
    res.setdefault("Q03",("PASS","không có tệp ẩn, không vercel.json"))
    web=[f for f in files if f.lower().endswith(('.html','.css','.js','.svg','.png','.jpg','.jpeg','.webp','.gif','.avif','.ico'))]
    bad=[f for f in web if not all(NAME_OK.match(p) for p in f.replace("\\","/").split("/"))]
    put("Q02",not bad,", ".join(bad) or "đạt")
    put("Q05",any(f.endswith(("tokens.css","DESIGN.md")) for f in files),"tokens.css/DESIGN.md")
    css="".join(open(os.path.join(root,f),encoding="utf-8",errors="ignore").read() for f in files if f.endswith(".css"))
    htmls=[f for f in files if f.endswith(".html")]
    titles={}; metas={}; all_regions=[]; inline_css=""
    for f in htmls:
        raw=open(os.path.join(root,f),encoding="utf-8").read(); p=Page(); p.feed(raw)
        inline_css+="".join(re.findall(r"<style[^>]*>(.*?)</style>",raw,re.S))+" ".join(re.findall(r'style="([^"]*)"',raw))
        put("Q01","noindex" in p.meta.get("robots","") and "nofollow" in p.meta.get("robots",""),f)
        put("Q11",bool(p.lang and p.lang.startswith("vi")) and "charset" in p.meta and "viewport" in p.meta,f)
        put("Q13",p.h1==1,f"{f}: {p.h1} H1")
        titles.setdefault(p.title.strip(),[]).append(f); metas.setdefault(p.meta.get("description","").strip(),[]).append(f)
        put("Q21",all(t in p.tags for t in ("header","main","footer")),f)
        for im in p.imgs:
            put("Q14","alt" in im,f"{f}: {im.get('src')}")
            put("Q15","width" in im and "height" in im,f"{f}: {im.get('src')}")
            if im.get("fetchpriority")=="high" and im.get("loading")=="lazy": put("Q16",False,f"{f}: {im.get('src')} vừa high vừa lazy")
        if p.main_imgs:
            h=p.main_imgs[0]
            put("Q16",h.get("loading")!="lazy" and h.get("fetchpriority")=="high",f"{f}: ảnh đầu trong main {h.get('src')} loading={h.get('loading')} fetchpriority={h.get('fetchpriority')}")
            for im in p.main_imgs[1:]: put("Q17",im.get("loading")=="lazy",f"{f}: {im.get('src')}")
        canon=re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"',raw)
        if canon and re.search(r"example\.(com|org)|localhost",canon.group(1)): put("Q26c",False,f"{f}: canonical trỏ {canon.group(1)}")
        for t,u in p.links:
            if re.match(r"^(/|[a-zA-Z]:\\|file:)",u): put("Q04",False,f"{f}: {u}")
            m=re.match(r"^https?://([^/]+)",u)
            if m and t in ("script","img","link","source","iframe") and not m.group(1).endswith(ALLOWED_HOSTS): put("Q24",False,f"{f}: {u}")
        tel=[u for t,u in p.links if u.startswith("tel:")]
        put("Q20",not p.phones_bare,f"{f}: {len(tel)} link tel; số chưa thành link: {p.phones_bare[:5]}")
        unl=[i for i in p.inputs if i.get("id") not in p.labels_for and "aria-label" not in i]
        put("Q25",not unl,f"{f}: {len(unl)} ô thiếu nhãn")
        all_regions+=p.regions
        if brief:
            text=re.sub(r"\b0\d{2,3}[ .]?\d{3}[ .]?\d{3,4}\b"," "," ".join(p.text)); bt=brief
            nums=set(re.findall(r"\d[\d.,]*\s*(?:\+|%|năm|khách|xe|phút|giờ|chữ số|ký tự)?",text))
            def core(n): return n.strip().rstrip(".,")  # bo dau cau cuoi cau dinh vao so (vd "nam 2019,")
            sus=[n for n in nums if re.search(r"\d{2,}",n) and core(n) not in bt and n.strip() not in bt and not re.fullmatch(r"0\d[\d ]*",n.strip()) and "24/7" not in n and not n.strip().endswith(("chữ số","ký tự"))]
            put("Q07a",not sus,f"{f}: số không có trong brief: {sorted(sus)[:8]}")
    for k in ("Q04","Q24"): res.setdefault(k,("PASS","đạt"))
    dup=[v for k,v in titles.items() if len(v)>1 or not k]+[v for k,v in metas.items() if len(v)>1 or not k]
    put("Q12",not dup,str(dup) if dup else "riêng từng trang")
    reg=[f for f in files if "editable-region" in f or "vung-sua" in f]
    if reg:
        rt=open(os.path.join(root,reg[0]),encoding="utf-8").read()
        miss=[r for r in all_regions if r not in rt]
        put("Q06",bool(all_regions) and not miss,f"{len(all_regions)} khối data-region; thiếu trong danh sách: {miss[:8]}")
    else: put("Q06",False,"không có tệp danh sách vùng sửa")
    allcss=css+inline_css
    anim=re.search(r"transition|animation|@keyframes",allcss)
    put("Q18",(not anim) or "prefers-reduced-motion" in allcss,"có animation" if anim else "không animation")
    m19=re.search(r"transition\s*:\s*all",allcss); put("Q19",not m19,"có transition: all" if m19 else "không dùng transition: all")
    tok="".join(open(os.path.join(root,f),encoding="utf-8").read() for f in files if f.endswith("tokens.css"))
    outside=re.findall(r"#[0-9a-fA-F]{3,6}\b",allcss.replace(tok,""))
    put("Q22",not outside,f"mã màu ngoài tokens: {outside[:6]}")
    tv=dict(re.findall(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})",tok))
    pairs=[(a,b) for a in tv for b in tv if ("text" in a or "ink" in a or "fg" in a) and ("bg" in b or "surface" in b)]
    low=[(a,b,round(contrast(tv[a],tv[b]),2)) for a,b in pairs if contrast(tv[a],tv[b])<4.5]
    if pairs: put("Q23",not low,f"cặp dưới 4.5: {low}" if low else f"{len(pairs)} cặp đạt")
    else: res["Q23"]=("N/A","không nhận diện được cặp token chữ/nền")
    check_core_blocks(root, htmls, put)
    out={k:{"ket_qua":v[0],"muc":SEV.get(k,"C"),"bang_chung":v[1]} for k,v in sorted(res.items())}
    print(json.dumps(out,ensure_ascii=False,indent=1))
    sys.exit(1 if any(v[0]=="FAIL" and SEV.get(k,"C") in ("NT","C") for k,v in res.items()) else 0)

if __name__=="__main__": main()
