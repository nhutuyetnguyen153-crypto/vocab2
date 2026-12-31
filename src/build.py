src=open('thuyen-den.html',encoding='utf-8').read()
cut=lambda a,b:src[src.index(a):src.index(b)]
css='''<style>*{box-sizing:border-box}body{margin:0;min-height:100vh;font:16px/1.45 Georgia,serif;color:#3b2414;background:#2a160d repeating-linear-gradient(90deg,#7a2f3a 0 16px,#2f5d62 16px 27px,#b5793a 27px 46px,#4b3f72 46px 58px,#35603f 58px 76px,#2a160d 76px 79px);background-attachment:fixed}
main{max-width:720px;margin:auto;padding:12px;min-height:100vh;background:#f4e3bdf5;box-shadow:0 0 40px #000c;border-inline:8px solid #6b3a1f}header{text-align:center;border-bottom:3px double #8a6436}h1{color:#5a1717;margin:8px 0;font-size:27px}h2{margin:0 0 4px;color:#5a1717}
.card{background:#fdf6e3;border:2px solid #b08850;border-radius:6px 18px 18px 6px;padding:13px;margin:13px 0;box-shadow:inset 9px 0 14px -9px #6b3a1f,0 5px 12px #0004}.book{border-left:14px solid #7a2342}
button,.btn{display:inline-block;font:bold 15px Georgia,serif;border:0;border-radius:12px;padding:10px 14px;margin:4px;background:#6e1f1f;color:#fbf2dc;box-shadow:0 4px #3d0f0f;cursor:pointer}.alt{background:#fff6dc;color:#3b2414;box-shadow:0 4px #a9854f}
input,textarea{font:inherit;width:100%;padding:9px;margin:4px 0;border:2px solid #c9a56c;border-radius:9px;background:#fff}textarea{height:90px}img{max-width:100%;max-height:150px;display:block;margin:6px auto;border-radius:10px}.th{display:inline-block;width:31%;height:90px;object-fit:cover;margin:1%;vertical-align:top;cursor:pointer}
.games{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px;margin-top:12px}.g{border-radius:16px;padding:10px;text-align:center;color:#2a1650;box-shadow:0 5px #0004;display:flex;flex-direction:column;justify-content:space-between;gap:6px}.g button{padding:8px 10px;margin:2px}
table{width:100%;border-collapse:collapse}td,th{border-bottom:1px solid #c9a56c;padding:6px;text-align:left;vertical-align:top}
canvas{position:fixed;inset:0;width:100%;height:100%;touch-action:none;background:#141233}canvas[hidden]{display:none}</style>'''
head='<!doctype html>\n<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Thư Viện Từ Vựng</title><meta name="claude:search" content="Trang học từ vựng tiếng Anh: tạo bộ từ, thêm ảnh, chơi 17 trò qua 3 lượt, chấm điểm thang 10 và gửi từng trò cho học sinh.">'+css+'</head><body><main id="app"></main><canvas hidden></canvas><script>\n'
canvas='''const cv=document.querySelector('canvas'),x=cv.getContext('2d');let W,H,D_;
const size=()=>{D_=devicePixelRatio||1;W=Math.min(innerWidth,520);H=innerHeight;cv.style.width=W+'px';cv.style.left=(innerWidth-W)/2+'px';cv.width=W*D_;cv.height=H*D_};size();onresize=size;
'''
lib=cut('/* âm thanh */','function music()')+cut('const say=','/* vẽ */')+cut('const ell=','const stars=')+cut('const PAL=','function boat(b)')+cut('function burst(','const laneY=')
# chọn giọng + toạ độ theo khung giữa màn hình
app=open('app.js',encoding='utf-8').read().replace("ptr={a:e.clientX,","ptr={a:e.offsetX,").replace("y:e.clientY,down:1}","y:e.offsetY,down:1}").replace("ptr.a=e.clientX;ptr.y=e.clientY","ptr.a=e.offsetX;ptr.y=e.offsetY")
open('index.html','w',encoding='utf-8').write(head+canvas+lib+open('games.js',encoding='utf-8').read()+app+'</script></body></html>\n')
