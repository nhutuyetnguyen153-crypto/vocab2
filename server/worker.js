// Máy chủ lưu bài gửi học sinh (Cloudflare Workers + KV, gói Free). Binding KV tên: BAI
// Bài tự xóa sau 90 ngày. Link gắn với khóa riêng của từng bộ từ nên không ghi đè của nhau.
const H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Content-Type','Access-Control-Allow-Methods':'GET,POST,OPTIONS'};
const out=(b,s=200)=>new Response(b,{status:s,headers:{...H,'Content-Type':'application/json'}});
export default{async fetch(req,env){
  if(req.method=='OPTIONS')return new Response(null,{headers:H});
  const path=new URL(req.url).pathname;
  try{
    const m=path.match(/^\/b\/([0-9a-f]{32})$/);
    if(req.method=='GET'&&m){const d=await env.BAI.get(m[1]);return d?out(d):out('{}',404)}
    if(req.method=='POST'&&path=='/b'){
      const text=await req.text();if(text.length>1500000)return out('{"e":"lon"}',413);
      const{k,d}=JSON.parse(text);
      if(typeof k!='string'||k.length<20||!d||!Array.isArray(d.words)||d.words.length>200)return out('{}',400);
      if(!d.words.every(w=>!w.img||/^(https:\/\/|data:image\/(jpeg|png|webp);base64,)/.test(w.img)))return out('{}',400);
      const h=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(k));
      const id=[...new Uint8Array(h)].slice(0,16).map(v=>v.toString(16).padStart(2,'0')).join('');
      await env.BAI.put(id,JSON.stringify(d),{expirationTtl:90*86400});
      return out(JSON.stringify({id,exp:Date.now()+90*86400000}));
    }
    return out('{}',404);
  }catch(e){return out('{"e":"loi"}',503)} // hết hạn mức trong ngày: báo lỗi, không tính phí
}};
