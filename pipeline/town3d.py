"""Sticky Town 3D renderer: GPU ray-marched 3D stickmen/houses (moderngl) + cairo overlays + render.py audio/captions."""
import os, sys, math
import numpy as np
import cairo, moderngl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
import render as R

W, H = E.W, E.H

FS = r"""
#version 330
uniform vec2 res; uniform float time;
uniform vec3 camPos; uniform vec3 camTgt; uniform float fl;
uniform vec3 JA[14]; uniform vec3 JB[14];
uniform float visA; uniform float visB;
uniform vec4 houses[128]; uniform int nH;
uniform vec3 hcol[16];
uniform vec4 lots[16]; uniform int nL;
uniform float fogk; uniform float tmax;
out vec4 frag;
const vec3 SUN = normalize(vec3(0.55, 0.75, 0.45));

float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float v=0., a=0.5; for(int i=0;i<5;i++){ v+=a*noise(p); p*=2.03; a*=0.5; } return v; }

float sdCap(vec3 p, vec3 a, vec3 b, float r){ vec3 pa=p-a, ba=b-a; float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.); return length(pa-ba*h)-r; }
float sdBox(vec3 p, vec3 b){ vec3 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.); }
float sdRBox(vec3 p, vec3 b, float r){ return sdBox(p,b-r)-r; }
float smin(float a, float b, float k){ float h=clamp(0.5+0.5*(b-a)/k,0.,1.); return mix(b,a,h)-k*h*(1.-h); }
vec2 opU(vec2 a, vec2 b){ return a.x<b.x?a:b; }
float roofSD(vec3 q){ float w=1.5, hh=1.15; float L=sqrt(w*w+hh*hh);
  float s=(abs(q.x)*hh + q.y*w - w*hh)/L; return max(max(s,-q.y), abs(q.z)-1.25); }

vec2 figure(vec3 p, vec3 J[14], float vis, float bodyMat, bool cap){
  if(vis<0.5) return vec2(1e9,0.);
  float bb=length(p-J[2])-1.5;
  if(bb>0.4) return vec2(bb,0.);
  float r=0.075;
  float d=sdCap(p,J[2],J[1],r*1.15);
  d=smin(d,sdCap(p,J[1],J[3],r),0.05); d=smin(d,sdCap(p,J[1],J[6],r),0.05);
  d=smin(d,sdCap(p,J[3],J[4],r),0.04); d=smin(d,sdCap(p,J[4],J[5],r),0.04);
  d=smin(d,sdCap(p,J[6],J[7],r),0.04); d=smin(d,sdCap(p,J[7],J[8],r),0.04);
  d=smin(d,sdCap(p,J[2],J[9],r*1.05),0.05); d=smin(d,sdCap(p,J[9],J[10],r),0.04);
  d=smin(d,sdCap(p,J[2],J[11],r*1.05),0.05); d=smin(d,sdCap(p,J[11],J[12],r),0.04);
  d=min(d,length(p-J[5])-0.095); d=min(d,length(p-J[8])-0.095);
  d=min(d,length(p-J[10]-vec3(0.,0.03,0.))-0.1); d=min(d,length(p-J[12]-vec3(0.,0.03,0.))-0.1);
  vec2 res=vec2(d,bodyMat);
  vec3 hp=J[0]; vec3 fw=J[13];
  vec3 side=normalize(cross(vec3(0.,1.,0.),fw));
  res=opU(res, vec2(length(p-hp)-0.29, bodyMat+1.));
  vec3 e1=hp+fw*0.255+side*0.1+vec3(0.,0.04,0.);
  vec3 e2=hp+fw*0.255-side*0.1+vec3(0.,0.04,0.);
  res=opU(res, vec2(min(length(p-e1),length(p-e2))-0.052, 9.));
  if(cap){
    float cd=max(length(p-hp)-0.315, -(p.y-(hp.y+0.07)));
    vec3 q=p-(hp+fw*0.25+vec3(0.,0.08,0.));
    float br=max(length(vec2(dot(q,fw)*0.85, dot(q,side)))-0.24, abs(q.y)-0.022);
    res=opU(res, vec2(min(cd,br), 8.));
  }
  return res;
}

vec2 house(vec3 p, vec4 h, int i){
  float s=h.z; vec3 q=(p-vec3(h.x,0.,h.y))/s;
  float bb=sdBox(q-vec3(0.,1.7,0.),vec3(1.7,1.9,1.5));
  if(bb>0.3) return vec2(bb*s,0.);
  vec2 r=vec2(sdRBox(q-vec3(0.,1.,0.),vec3(1.2,1.,1.),0.05), 20.+float(i));
  r=opU(r, vec2(roofSD(q-vec3(0.,1.97,0.))-0.04, 40.+float(i)));
  r=opU(r, vec2(sdRBox(q-vec3(0.78,2.6,-0.25),vec3(0.15,0.42,0.15),0.02), 40.+float(i)));
  r=opU(r, vec2(sdRBox(q-vec3(0.,0.63,1.0),vec3(0.3,0.63,0.07),0.03), 3.));
  r=opU(r, vec2(length(q-vec3(0.18,0.62,1.08))-0.045, 10.));
  r=opU(r, vec2(sdRBox(q-vec3(-0.72,1.25,1.0),vec3(0.25,0.25,0.06),0.03), 4.));
  r=opU(r, vec2(sdRBox(q-vec3(0.72,1.25,1.0),vec3(0.25,0.25,0.06),0.03), 4.));
  r=opU(r, vec2(sdBox(q-vec3(0.,0.04,1.25),vec3(0.42,0.04,0.22)), 5.));
  r.x*=s; return r;
}
vec2 lotSign(vec3 p, vec4 l){
  float s=l.z; vec3 q=(p-vec3(l.x+1.15,0.,l.y+1.05))/s;
  float bb=sdBox(q-vec3(0.,0.8,0.),vec3(0.6,0.9,0.2)); if(bb>0.3) return vec2(bb*s,0.);
  vec2 r=vec2(sdBox(q-vec3(0.,0.5,0.),vec3(0.045,0.5,0.045)),5.);
  r=opU(r, vec2(sdRBox(q-vec3(0.,1.05,0.05),vec3(0.42,0.26,0.035),0.02),11.));
  r.x*=s; return r;
}
const vec2 TREES[10]=vec2[10](vec2(5.15,5.15),vec2(-5.15,5.15),vec2(8.85,5.15),vec2(-8.85,-8.85),vec2(19.15,-8.85),
  vec2(-19.15,5.15),vec2(5.15,-19.15),vec2(-8.85,-19.15),vec2(19.15,19.15),vec2(-19.15,19.15));
vec2 trees(vec3 p){
  vec2 r=vec2(1e9,0.);
  for(int i=0;i<10;i++){
    vec3 q=p-vec3(TREES[i].x,0.,TREES[i].y);
    float bd=length(q-vec3(0.,2.,0.))-2.3;
    if(bd>0.5){ r.x=min(r.x,bd); continue; }
    r=opU(r, vec2(sdCap(q,vec3(0.),vec3(0.,1.5,0.),0.17),12.));
    float lv=length(q-vec3(0.,2.3,0.))-1.1;
    lv=smin(lv,length(q-vec3(0.45,2.95,0.2))-0.75,0.3);
    lv=smin(lv,length(q-vec3(-0.5,2.7,-0.2))-0.7,0.3);
    lv+=0.05*sin(6.*q.x)*sin(6.*q.y)*sin(6.*q.z);
    r=opU(r, vec2(lv*0.8,13.));
  }
  return r;
}
vec2 map(vec3 p){
  vec2 r=vec2(p.y,1.);
  r=opU(r, trees(p));
  for(int i=0;i<128;i++){ if(i>=nH) break; if(houses[i].z>0.01) r=opU(r,house(p,houses[i],int(houses[i].w+0.5)%16)); }
  for(int i=0;i<16;i++){ if(i>=nL) break; if(lots[i].z>0.01) r=opU(r,lotSign(p,lots[i])); }
  r=opU(r, figure(p,JA,visA,6.,true));
  r=opU(r, figure(p,JB,visB,16.,false));
  return r;
}
vec3 nrm(vec3 p){ const vec2 k=vec2(1.,-1.); float e=0.0015;
  return normalize(k.xyy*map(p+k.xyy*e).x + k.yyx*map(p+k.yyx*e).x + k.yxy*map(p+k.yxy*e).x + k.xxx*map(p+k.xxx*e).x); }
float shadow(vec3 ro, vec3 rd){ float res=1., t=0.03;
  for(int i=0;i<70;i++){ float h=map(ro+rd*t).x; res=min(res,9.*h/t); t+=clamp(h,0.03,0.7); if(res<0.002||t>35.) break; }
  return clamp(res,0.,1.); }
float ao(vec3 p, vec3 n){ float o=0., s=1.; for(int i=1;i<=5;i++){ float h=0.07*float(i); o+=(h-map(p+n*h).x)*s; s*=0.72; } return clamp(1.-1.8*o,0.,1.); }
vec3 sky(vec3 rd){
  vec3 c=mix(vec3(0.78,0.9,1.0), vec3(0.3,0.56,0.95), clamp(rd.y*1.7,0.,1.));
  float s=max(dot(rd,SUN),0.); c+=vec3(1.,0.9,0.7)*pow(s,500.)*4.+vec3(1.,0.85,0.6)*pow(s,6.)*0.2;
  if(rd.y>0.01){ vec2 uv=rd.xz/rd.y*0.5+vec2(time*0.015,0.); float cl=smoothstep(0.5,0.8,fbm(uv)); c=mix(c,vec3(1.),cl*0.85*clamp(rd.y*4.,0.,1.)); }
  return c;
}
vec3 albedo(float m, vec3 p, out float sp){
  sp=0.;
  if(m<1.5){
    vec3 g=vec3(0.25,0.55,0.18)*(0.7+0.5*fbm(p.xz*0.12))*(0.88+0.2*noise(p.xz*2.5));
    // city: 14m blocks, roads at block edges, sidewalks, 2x2 lots per block
    if(abs(p.x)<49.4 && p.z<35.4 && p.z>-49.4){
      vec2 l=mod(p.xz+7.,14.)-7.; vec2 a=abs(l); float mm=max(a.x,a.y);
      if(mm>5.4){
        g=vec3(0.24,0.24,0.26)*(0.9+0.12*noise(p.xz*3.));
        if(a.x>6.88 && a.y<5.4 && mod(p.z,3.)<1.6) g=vec3(0.95,0.82,0.25);
        if(a.y>6.88 && a.x<5.4 && mod(p.x,3.)<1.6) g=vec3(0.95,0.82,0.25);
      } else if(mm>4.85){
        g=vec3(0.74,0.73,0.70)*(0.92+0.08*noise(p.xz*6.));
      } else {
        vec2 ll=abs(a-2.5);
        if(max(ll.x,ll.y)<2.0){
          float hh=hash(floor((p.xz+7.)/14.)*3.7+sign(l)*1.3);
          if(hh<0.7) g=vec3(0.58,0.43,0.29)*(0.85+0.15*noise(p.xz*4.));
        }
      }
    }
    return g;
  }
  if(m<3.5) { sp=0.1; return vec3(0.52,0.3,0.15); }
  if(m<4.5) { sp=0.8; return vec3(0.55,0.78,0.95); }
  if(m<5.5) return vec3(0.52,0.35,0.21);
  if(m<6.5) { sp=0.3; return vec3(0.94,0.94,0.96); }
  if(m<7.5) { sp=0.45; return vec3(0.96,0.96,0.97); }
  if(m<8.5) { sp=0.2; return vec3(0.98,0.5,0.1); }
  if(m<9.5) { sp=0.9; return vec3(0.02); }
  if(m<10.5) { sp=0.9; return vec3(0.95,0.78,0.3); }
  if(m<11.5) return vec3(0.97,0.95,0.88);
  if(m<12.5) return vec3(0.42,0.27,0.15);
  if(m<13.5) return vec3(0.27,0.6,0.24)*(0.85+0.3*noise(p.xy*3.));
  if(m<14.5) return vec3(0.38,0.62,0.3);
  if(m<16.5) { sp=0.3; return vec3(0.62,0.68,0.82); }
  if(m<17.5) { sp=0.45; return vec3(0.66,0.72,0.86); }
  if(m<39.5) { sp=0.05; return hcol[int(m-20.+0.5)]; }
  return mix(vec3(0.62,0.2,0.14), hcol[int(m-40.+0.5)]*0.55, 0.3);
}
void main(){
  vec2 uv=(gl_FragCoord.xy-0.5*res)/res.y;
  vec3 fw=normalize(camTgt-camPos); vec3 rt=normalize(cross(fw,vec3(0.,1.,0.))); vec3 up=cross(rt,fw);
  vec3 rd=normalize(uv.x*rt+uv.y*up+fl*fw);
  vec3 ro=camPos;
  float t=0.05, m=-1.;
  for(int i=0;i<220;i++){ vec2 h=map(ro+rd*t); if(h.x<0.0012*t){ m=h.y; break; } t+=h.x*0.9; if(t>tmax) break; }
  vec3 col;
  if(m<0.){ col=sky(rd); }
  else {
    vec3 p=ro+rd*t; vec3 n=nrm(p); float sp; vec3 alb=albedo(m,p,sp);
    float dif=clamp(dot(n,SUN),0.,1.);
    float sh=dif>0.001?shadow(p+n*0.01,SUN):0.;
    float a=ao(p,n);
    vec3 lin=dif*sh*vec3(1.3,1.17,1.0)*1.25;
    lin+=(0.55+0.45*n.y)*vec3(0.5,0.64,0.9)*0.55*a;
    lin+=clamp(dot(n,normalize(vec3(-SUN.x,0.,-SUN.z))),0.,1.)*vec3(0.4,0.35,0.25)*0.22*a;
    col=alb*lin;
    vec3 hv=normalize(SUN-rd); col+=sp*pow(clamp(dot(n,hv),0.,1.),48.)*sh*0.9;
    col+=alb*pow(1.-clamp(dot(n,-rd),0.,1.),3.)*0.18*a;
    float fog=1.-exp(-fogk*t*t);
    col=mix(col, sky(rd)*0.95, fog);
  }
  col*=0.6; col=(col*(2.51*col+0.03))/(col*(2.43*col+0.59)+0.14);
  col=pow(clamp(col,0.,1.), vec3(1./2.2));
  col=clamp(mix(vec3(dot(col,vec3(0.299,0.587,0.114))), col, 1.3),0.,1.);
  frag=vec4(col,1.);
}
"""
VS = """
#version 330
in vec2 in_pos;
void main(){ gl_Position = vec4(in_pos, 0.0, 1.0); }
"""

HOUSE_COLS = [(0.98, 0.86, 0.55), (0.55, 0.75, 0.96), (0.96, 0.62, 0.62), (0.66, 0.88, 0.6), (0.85, 0.72, 0.96),
              (0.99, 0.72, 0.46), (0.6, 0.9, 0.9), (0.96, 0.95, 0.74), (0.9, 0.6, 0.8), (0.7, 0.8, 0.98),
              (0.8, 0.92, 0.55), (0.98, 0.8, 0.7), (0.62, 0.9, 0.78), (0.9, 0.82, 0.62), (0.75, 0.75, 0.95), (0.95, 0.7, 0.55)]

class GL:
    def __init__(self):
        self.ctx = moderngl.create_standalone_context()
        self.prog = self.ctx.program(vertex_shader=VS, fragment_shader=FS)
        vbo = self.ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], 'f4').tobytes())
        self.vao = self.ctx.simple_vertex_array(self.prog, vbo, 'in_pos')
        self.fbo = self.ctx.simple_framebuffer((W, H), components=4)
        self.set('res', (float(W), float(H)))
        self.set('hcol', HOUSE_COLS)

    def set(self, k, v):
        if k in self.prog:
            self.prog[k].value = v

    def render(self, sc, tt):
        self.set('time', tt); self.set('fogk', float(sc.get('fog', 0.00016))); self.set('tmax', float(sc.get('tmax', 160.0)))
        self.set('camPos', tuple(sc['cam'])); self.set('camTgt', tuple(sc['tgt'])); self.set('fl', sc.get('fl', 1.35))
        for key, vk in (('A', 'visA'), ('B', 'visB')):
            j = sc.get(key)
            if j is None:
                self.set(vk, 0.0); self.set('J' + key, [(0.0, -50.0, 0.0)] * 14)
            else:
                self.set(vk, 1.0); self.set('J' + key, [tuple(map(float, x)) for x in j])
        hs = sc.get('houses', [])[:128]
        self.set('nH', len(hs)); self.set('houses', [tuple(map(float, h)) for h in hs] + [(0.0, 0.0, 0.0, 0.0)] * (128 - len(hs)))
        ls = sc.get('lots', [])[:16]
        self.set('nL', len(ls)); self.set('lots', [tuple(map(float, l)) for l in ls] + [(0.0, 0.0, 0.0, 0.0)] * (16 - len(ls)))
        self.fbo.use(); self.fbo.clear()
        self.vao.render(moderngl.TRIANGLE_STRIP)
        data = self.fbo.read(components=4)
        img = np.frombuffer(data, np.uint8).reshape(H, W, 4)[::-1]
        return img

_gl = None
def gl():
    global _gl
    if _gl is None: _gl = GL()
    return _gl

# ---------------------------------------------------------------- camera projection (matches shader)
def project(sc, P):
    cam = np.array(sc['cam'], float); tgt = np.array(sc['tgt'], float); fl = sc.get('fl', 1.35)
    fw = tgt - cam; fw /= np.linalg.norm(fw)
    rt = np.cross(fw, [0, 1, 0]); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    v = np.array(P, float) - cam; z = v @ fw
    if z < 0.1: return None
    ux, uy = (v @ rt) / z * fl, (v @ up) / z * fl
    return (ux * H + W / 2, H / 2 - uy * H, z)

# ---------------------------------------------------------------- 3D stickman poses
def _lerp(a, b, u): return a + (b - a) * u
def ez(u): return E.ease(max(0.0, min(1.0, u)))

def POSE(name, t):
    st = dict(bob=0.012 * math.sin(t * 2.2), lean=0.0, aL=(0.0, 0.17, 0.12, 0.1), aR=(0.0, 0.17, 0.12, 0.1),
              lL=(0.0, 0.07, 0.0, 0.05), lR=(0.0, 0.07, 0.0, 0.05), tilt=0.0)
    if name == 'walk':
        s, c = math.sin(t * 7.5), math.cos(t * 7.5)
        st.update(bob=0.045 * abs(c), aL=(0.55 * s, 0.14, 0.55 * s + 0.35, 0.1), aR=(-0.55 * s, 0.14, -0.55 * s + 0.35, 0.1),
                  lL=(-0.5 * s, 0.05, -0.5 * s - 0.7 * max(0, c), 0.04), lR=(0.5 * s, 0.05, 0.5 * s - 0.7 * max(0, -c), 0.04), lean=0.06)
    elif name == 'wave':
        st.update(aR=(0.25, 2.3, 0.15, 2.85 + 0.4 * math.sin(t * 11)), tilt=0.12)
    elif name == 'point':
        st.update(aR=(1.35, 0.3, 1.45, 0.22), lean=0.05)
    elif name == 'cheer':
        b = abs(math.sin(t * 7))
        st.update(bob=0.1 * b, aL=(0.2, 2.55 + 0.1 * b, 0.1, 2.85), aR=(0.2, 2.55 + 0.1 * b, 0.1, 2.85),
                  lL=(0.0, 0.12, -0.2 * b, 0.1), lR=(0.0, 0.12, -0.2 * b, 0.1))
    elif name == 'shrug':
        st.update(aL=(0.35, 0.55, 0.9, 1.7), aR=(0.35, 0.55, 0.9, 1.7), tilt=0.22, bob=-0.02)
    elif name == 'present':
        st.update(aL=(0.5, 0.9, 0.7, 1.3), aR=(0.5, 0.9, 0.7, 1.3))
    elif name == 'sad':
        st.update(lean=0.18, tilt=0.35, aL=(0.05, 0.08, 0.05, 0.05), aR=(0.05, 0.08, 0.05, 0.05))
    return st

def stick3d(x, z, face, pose, t, s=1.0):
    f = np.array([math.sin(face), 0, math.cos(face)]); up = np.array([0.0, 1.0, 0.0]); r = np.cross(up, f)
    P = POSE(pose, t)
    base = np.array([x, 0.0, z])
    hip = base + up * (0.95 + P['bob']) * s
    td = up * math.cos(P['lean']) + f * math.sin(P['lean'])
    neck = hip + td * 0.74 * s
    hd = td * math.cos(P['tilt']) + f * math.sin(P['tilt']) * 0.6
    hd /= np.linalg.norm(hd)
    head = neck + hd * 0.37 * s
    def ldir(sw, ab, sg):
        d = f * math.sin(sw) + (r * sg * math.sin(ab) - up * math.cos(ab)) * math.cos(sw)
        return d / np.linalg.norm(d)
    J = [None] * 14
    J[0], J[1], J[2] = head, neck, hip
    for (sh_i, el_i, ha_i, key, sg) in ((3, 4, 5, 'aL', 1), (6, 7, 8, 'aR', -1)):
        a = P[key]; sh = neck - up * 0.07 * s + r * sg * 0.13 * s
        el = sh + ldir(a[0], a[1], sg) * 0.42 * s; ha = el + ldir(a[2], a[3], sg) * 0.4 * s
        J[sh_i], J[el_i], J[ha_i] = sh, el, ha
    for (kn_i, ft_i, key, sg) in ((9, 10, 'lL', 1), (11, 12, 'lR', -1)):
        l = P[key]; hp = hip + r * sg * 0.07 * s
        kn = hp + ldir(l[0], l[1], sg) * 0.48 * s; ft = kn + ldir(l[2], l[3], sg) * 0.47 * s
        J[kn_i], J[ft_i] = kn, ft
    fwd = f * math.cos(P['tilt'] * 0.3) - up * math.sin(P['tilt'] * 0.3)
    J[13] = fwd / np.linalg.norm(fwd)
    return J

# ---------------------------------------------------------------- overlays
def tag(c, x, y, txt, size=44, bg="#111111", fg="#ffffff", alpha=1.0, s=1.0):
    size *= s
    w = E.text_w(c, txt, size) + 50 * s; h = size + 34 * s
    px = x  # pointer stays on the target; the box is kept inside the frame
    x = min(max(x, w / 2 + 16), W - w / 2 - 16)
    px = min(max(px, x - w / 2 + 24 * s), x + w / 2 - 24 * s)
    c.save(); c.push_group()
    E.rrect(c, x - w / 2, y - h / 2, w, h, h / 2.4); E.src(c, bg); c.fill_preserve()
    E.src(c, (1, 1, 1, 0.9)); c.set_line_width(5 * s); c.stroke()
    c.move_to(px - 16 * s, y + h / 2 - 2); c.line_to(px, y + h / 2 + 18 * s); c.line_to(px + 16 * s, y + h / 2 - 2); c.close_path(); E.src(c, bg); c.fill()
    E.text(c, txt, x, y + 2 * s, size, fg)
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()

def _poly_prism(cx, cz, foot, h):
    """foot: list of (dx,dz). returns bottom pts, top pts (3D)."""
    return [(cx + dx, 0.05, cz + dz) for dx, dz in foot], [(cx + dx, h, cz + dz) for dx, dz in foot]

def ghost_shapes(g):
    """Scaled blueprint (g['sc'] shrinks it to fit a city block)."""
    sc = g.get('sc', 1.0); x0, z0 = g['x'], g['z']
    S = lambda P: (x0 + (P[0] - x0) * sc, P[1] * sc, z0 + (P[2] - z0) * sc)
    return [([S(P) for P in b], [S(P) for P in t], [(S(a), S(c)) for a, c in ex]) for b, t, ex in _ghost_raw(g)]

def _ghost_raw(g):
    k, x, z, p = g['kind'], g['x'], g['z'], g.get('p', 1.0)
    if k == 'townhall': k = 'school'
    rect = lambda w, d: [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
    out = []
    if k == 'school':
        w, d, h = 16, 9, 6 * p
        b, t = _poly_prism(x, z, rect(w, d), h)
        ridge = [((x - w / 2, h, z), (x - w / 2, h + 3 * p, z)), ((x + w / 2, h, z), (x + w / 2, h + 3 * p, z)),
                 ((x - w / 2, h + 3 * p, z), (x + w / 2, h + 3 * p, z))]
        ridge += [((x - w / 2, h, z - d / 2), (x - w / 2, h + 3 * p, z)), ((x - w / 2, h, z + d / 2), (x - w / 2, h + 3 * p, z)),
                  ((x + w / 2, h, z - d / 2), (x + w / 2, h + 3 * p, z)), ((x + w / 2, h, z + d / 2), (x + w / 2, h + 3 * p, z)),
                  ((x, h + 3 * p, z), (x, h + 7 * p, z))]  # flag pole
        out.append((b, t, ridge))
    elif k == 'park':
        b, t = _poly_prism(x, z, rect(16, 14), 0.4 * p)
        trees = []
        for tx, tz in ((-5, -4), (4, -5), (-4, 4), (5, 3), (0, 0)):
            trees.append(((x + tx, 0.05, z + tz), (x + tx, 3.5 * p, z + tz)))
        out.append((b, t, trees))
    elif k == 'stadium':
        n = 16; foot = [(13 * math.cos(2 * math.pi * i / n), 9 * math.sin(2 * math.pi * i / n)) for i in range(n)]
        b, t = _poly_prism(x, z, foot, 6 * p)
        inner = [(7 * math.cos(2 * math.pi * i / n) + x, 0.1, 4 * math.sin(2 * math.pi * i / n) + z) for i in range(n)]
        out.append((b, t, [(inner[i], inner[(i + 1) % n]) for i in range(n)]))
    elif k == 'downtown':
        for ox, oz, w, h in ((-5, 0, 5, 18), (2, -2, 6, 26), (8, 2, 4, 13), (-1, 6, 5, 10)):
            b, t = _poly_prism(x + ox, z + oz, rect(w, w), h * p)
            out.append((b, t, []))
    return out

def ghost(c, sc, g):
    a = g.get('a', 1.0) * min(1.0, g.get('p', 1.0) * 3)
    if a <= 0.01 or g.get('p', 1.0) <= 0: return
    cyan = (0.35, 0.88, 1.0)
    for bottom, top, extra in ghost_shapes(g):
        pb = [project(sc, P) for P in bottom]; pt = [project(sc, P) for P in top]
        if any(q is None for q in pb + pt): continue
        n = len(pb)
        segs = [(pb[i], pb[(i + 1) % n]) for i in range(n)] + [(pt[i], pt[(i + 1) % n]) for i in range(n)]
        step = 1 if n <= 4 else 2
        segs += [(pb[i], pt[i]) for i in range(0, n, step)]
        for P0, P1 in extra:
            q0, q1 = project(sc, P0), project(sc, P1)
            if q0 and q1: segs.append((q0, q1))
        # translucent footprint + roof faces
        for poly, fa in ((pb, 0.16), (pt, 0.10)):
            c.move_to(poly[0][0], poly[0][1])
            for q in poly[1:]: c.line_to(q[0], q[1])
            c.close_path(); E.src(c, cyan + (fa * a,)); c.fill()
        for wdt, al in ((14, 0.18), (4, 0.95)):
            for q0, q1 in segs:
                c.move_to(q0[0], q0[1]); c.line_to(q1[0], q1[1])
            E.src(c, (cyan if wdt > 5 else (0.85, 0.97, 1.0)) + (al * a,)); c.set_line_width(wdt); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def hud(c, pop):
    E.rrect(c, 640, 92, 400, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill()
    E.text(c, f"POPULATION: {pop}", 840, 120, 30, "#ffe600")

def draw_frame3d(c, story, b, bt, dur, tt, chars):
    sc = b['scene'](bt, dur, tt)
    img = gl().render(sc, tt)
    surf = c.get_target(); surf.flush()
    buf = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, buffer=surf.get_data())
    buf[:, :W, 0] = img[:, :, 2]; buf[:, :W, 1] = img[:, :, 1]; buf[:, :W, 2] = img[:, :, 0]; buf[:, :W, 3] = 255
    surf.mark_dirty()
    for g in sc.get('ghosts', []):
        ghost(c, sc, g)
    for lab in sc.get('labels', []):
        P, txt = lab[0], lab[1]; k = lab[2] if len(lab) > 2 else {}
        pr = project(sc, P)
        if pr is None: continue
        sz = max(0.55, min(1.4, 9.0 / pr[2])) * k.get('s', 1.0)
        a = k.get('a', 1.0)
        if a > 0.01:
            tag(c, pr[0], pr[1], txt, k.get('size', 40), k.get('bg', '#111111'), k.get('fg', '#ffffff'), a, sz)
    if sc.get('arrow') is not None:
        pr = project(sc, sc['arrow'])
        if pr:
            x, y = pr[0], pr[1] - 30 - 18 * abs(math.sin(tt * 8))
            E.src(c, "#ffe600"); c.move_to(x - 42, y - 70); c.line_to(x + 42, y - 70); c.line_to(x, y); c.close_path(); c.fill_preserve()
            E.src(c, "#111111"); c.set_line_width(6); c.stroke()
    E.vignette(c, 0.28)
    if story.get('hud_fn'): story['hud_fn'](c, story)
    else: hud(c, story.get('population', 0))
    if b.get('flash'):
        a = max(0, 1 - bt / 0.25)
        if a > 0: E.rect(c, 0, 0, W, H, (1, 1, 1, a))
    title = b.get('title')
    if title:
        ta = b.get('title_at', 0)
        if bt >= ta:
            E.draw_title(c, title, bt - ta, y=b.get('title_y', 330), col=b.get('title_col', '#ffe600'), box=b.get('title_box', '#111111'), size=b.get('title_size', 80))

R.draw_frame = draw_frame3d

if __name__ == "__main__":
    import importlib
    mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]
    pf = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    total, tl = R.build(mod.STORY, out, pf)
    print("total", round(total, 2), "beats", [(round(s, 2), round(d, 2)) for s, d in tl])
