"""Sticky Town 3D renderer: GPU ray-marched 3D stickmen/houses (moderngl) + cairo overlays + render.py audio/captions."""
import os, sys, math
import itertools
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
uniform vec3 JC[84]; uniform vec4 crowdI[6];        // townsfolk: 6 extra stickmen (x: visible, y: colour 0-5)
uniform vec4 cars[8]; uniform int nCar;             // x, z, heading, colour 0-3
uniform vec4 dogs[4]; uniform int nDog;             // x, z, heading, walk phase
layout(std140) uniform HouseBlock { vec4 houses[640]; }; uniform int nH; uniform float roadX;    // roadX: half width of the street grid
uniform vec4 hblk[64]; uniform vec4 hrng[64]; uniform int nB;     // houses grouped by city block: box centre/half size (x,z), then first/last house and height
uniform vec3 hcol[16];
uniform vec4 lots[16]; uniform int nL;
uniform float fogk; uniform float tmax;
uniform float parkP; uniform float schoolP; uniform float hallP;   // 0..1: how far each building has risen
uniform vec4 portal; uniform float portalEyes;       // portal: x, z, radius, open 0..1; eyes: how many red eyes look out
uniform vec4 prp[6]; uniform vec4 prq[6];             // story props: x,y,z,type (1 box, 2 umbrella, 3 sandwich, 4 bus, 5 bench, 6 pen, 7 red button, 8 laptop) | heading, scale, open 0..1, colour 0..3
uniform float winK;                                  // how strongly windows shine at night
uniform float cast2;                                 // 1 = the 2026-12-21 characters (clothes, real faces, outline); 0 = the old stickmen
uniform vec4 fEx[8]; uniform vec4 fLk[8];            // per figure (A, B, crowd 0-5): mouth open, smile, brow (+angry), eye open | look x, y, badge, hair style
uniform vec3 fCol[40];                               // per figure: skin, top, trousers, hat/hair, shoes
float gC=1e9;                                        // distance to the nearest character (for the outline)
uniform float bCap;                                  // B wears a pink cap (Instagram Henry)
uniform vec4 flyP; uniform vec4 flyR;               // one loose house: x, y, z of its middle, scale | yaw, pitch, roll, colour index
uniform vec4 rope[8]; uniform int nR;               // a 3D rope: points, w = thickness
uniform float xmas; uniform vec2 wOut;             // Christmas lights on the roofs 0..1; blackout ring around the portal: dark from radius y (inner) to x (outer)
uniform float night; uniform vec4 glowP; uniform vec4 crack; uniform float bDark;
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

float sdRC(vec3 p, vec3 a, vec3 b, float r1, float r2){
  vec3 ba=b-a; float l2=dot(ba,ba); float rr=r1-r2; float a2=l2-rr*rr; float il2=1./l2;
  vec3 pa=p-a; float y=dot(pa,ba); float z=y-l2; vec3 xv=pa*l2-ba*y; float x2=dot(xv,xv);
  float y2=y*y*l2; float z2=z*z*l2; float kk=sign(rr)*rr*rr*x2;
  if(sign(z)*a2*z2>kk) return sqrt(x2+z2)*il2-r2;
  if(sign(y)*a2*y2<kk) return sqrt(x2+y2)*il2-r1;
  return (sqrt(x2*a2*il2)+y*rr)*il2-r1;
}
vec2 figure(vec3 p, vec3 J[14], float vis, float bodyMat, bool cap){
  if(vis<0.5) return vec2(1e9,0.);
  float bb=length(p-J[2])-1.5;
  if(bb>0.4) return vec2(bb,0.);
  // v2 body: chest, tapered limbs, hands, shoes; townsfolk (bodyMat >= 80) get skin, pants, shoes and hair
  float k=length(J[1]-J[2])/0.74;                      // figure scale (kids are smaller)
  bool folk=bodyMat>79.5;
  float km=folk?bodyMat+1.:bodyMat, pm=folk?100.:bodyMat, sm=folk?101.:(bodyMat>15.5?bodyMat:70.);
  vec3 fwf=normalize(vec3(J[13].x,0.,J[13].z)+vec3(1e-4,0.,0.));
  float dT=sdRC(p, J[2]+(J[1]-J[2])*0.02, mix(J[2],J[1],0.8), 0.15*k, 0.19*k);
  float dA=min(sdRC(p,J[3],J[4],0.075*k,0.062*k), sdRC(p,J[6],J[7],0.075*k,0.062*k));
  float dF=min(sdRC(p,J[4],J[5],0.06*k,0.048*k), sdRC(p,J[7],J[8],0.06*k,0.048*k));
  float dH=min(length(p-J[5]), length(p-J[8]))-0.066*k;
  float dL=min(sdRC(p,J[2],J[9],0.1*k,0.075*k), sdRC(p,J[2],J[11],0.1*k,0.075*k));
  dL=min(dL, min(sdRC(p,J[9],J[10],0.075*k,0.06*k), sdRC(p,J[11],J[12],0.075*k,0.06*k)));
  float dS=min(sdCap(p,J[10]-fwf*0.05*k+vec3(0.,0.02,0.),J[10]+fwf*0.13*k+vec3(0.,0.01,0.),0.068*k),
               sdCap(p,J[12]-fwf*0.05*k+vec3(0.,0.02,0.),J[12]+fwf*0.13*k+vec3(0.,0.01,0.),0.068*k));
  float dN=sdCap(p,J[1],mix(J[1],J[0],0.5),0.062*k);
  vec2 res=vec2(smin(dT,dA,0.06*k),bodyMat);
  res=opU(res,vec2(dF,folk?km:bodyMat)); res=opU(res,vec2(dH,km)); res=opU(res,vec2(dN,km));
  res=opU(res,vec2(dL,pm)); res=opU(res,vec2(dS,sm));
  vec3 hp=J[0]; vec3 fw=J[13];
  vec3 side=normalize(cross(vec3(0.,1.,0.),fw));
  res=opU(res, vec2(length(p-hp)-0.29*k, folk?km:bodyMat+1.));
  if(folk){ float hr=max(length(p-hp-vec3(0.,0.03,0.)-fw*(-0.03))-0.305*k, -(p.y-(hp.y+0.03*k)));
    res=opU(res, vec2(hr, 102.)); }
  vec3 e1=hp+(fw*0.255+side*0.1+vec3(0.,0.04,0.))*k;
  vec3 e2=hp+(fw*0.255-side*0.1+vec3(0.,0.04,0.))*k;
  res=opU(res, vec2(min(length(p-e1),length(p-e2))-0.052*k, (bodyMat>15.5 && bodyMat<17.5 && p.y<bDark*3.4)?18.:9.));
  if(cap){
    float cd=max(length(p-hp)-0.315*k, -(p.y-(hp.y+0.07*k)));
    vec3 q=(p-(hp+(fw*0.25+vec3(0.,0.08,0.))*k))/k;
    float br=max(length(vec2(dot(q,fw)*0.85, dot(q,side)))-0.24, abs(q.y)-0.022)*k;
    res=opU(res, vec2(min(cd,br), bodyMat>15.5?19.:8.));
  }
  return res;
}

// ---- characters v2: part ids 110 + 8*f + (0 head, 1 top, 2 trousers, 3 hat/hair, 4 shoes, 5 hands, 6 sole/white)
float sdEll(vec3 p, vec3 r){ float k0=length(p/r), k1=length(p/(r*r)); return k0*(k0-1.)/k1; }
vec2 figure2(vec3 p, vec3 J[14], int f){
  float k=length(J[1]-J[2])/0.74; float bb=length(p-J[2]-vec3(0.,0.12*k,0.))-1.45*k;
  if(bb>0.4) return vec2(bb,0.);
  float id=110.+8.*float(f); vec3 fw=J[13]; vec3 up=normalize(J[0]-J[1]); vec3 sd=normalize(cross(up,fw)); up=cross(fw,sd);
  vec3 fl=normalize(vec3(fw.x,0.,fw.z)+vec3(1e-4,0.,0.)); vec3 sf=vec3(fl.z,0.,-fl.x);
  vec3 ch=mix(J[2],J[1],0.72);
  // hoodie: soft barrel body, sleeves, cuffs, hood roll around the neck
  vec3 q=p-ch; vec3 lq=vec3(dot(q,sf),q.y,dot(q,fl));
  float top=sdRC(p,J[2]+vec3(0.,0.02*k,0.),ch,0.185*k,0.2*k);
  top=smin(top,sdCap(p,J[3]+(J[6]-J[3])*0.12,J[6]+(J[3]-J[6])*0.12,0.105*k),0.09*k);
  float sl=min(min(sdRC(p,J[3],J[4],0.092*k,0.078*k),sdRC(p,J[4],J[5],0.078*k,0.07*k)),min(sdRC(p,J[6],J[7],0.092*k,0.078*k),sdRC(p,J[7],J[8],0.078*k,0.07*k)));
  top=smin(top,sl,0.035*k);
  vec2 res=vec2(top,id+1.);
  { vec3 nq=p-mix(J[1],J[0],0.12); float h=dot(nq,up); float ring=length(vec2(length(nq-up*h)-0.125*k,h))-0.055*k; res.x=smin(res.x,ring,0.02*k); }
  float hd=min(length(p-J[5]-(J[5]-J[4])*0.12),length(p-J[8]-(J[8]-J[7])*0.12))-0.082*k; res=opU(res,vec2(hd,id+5.));
  float lg=min(min(sdRC(p,J[2],J[9],0.125*k,0.098*k),sdRC(p,J[9],J[10],0.098*k,0.085*k)),min(sdRC(p,J[2],J[11],0.125*k,0.098*k),sdRC(p,J[11],J[12],0.098*k,0.085*k)));
  res=opU(res,vec2(lg,id+2.));
  for(int s=0;s<2;s++){ vec3 a=s==0?J[10]:J[12]; vec3 c=p-a-fl*0.07*k-vec3(0.,0.03*k,0.); vec3 l=vec3(dot(c,sf),c.y,dot(c,fl));
    float sh=sdEll(l,vec3(0.105,0.095,0.185)*k); sh=max(sh,-(l.y+0.05*k)); res=opU(res,vec2(sh,id+4.));
    res=opU(res,vec2(sdRBox(l+vec3(0.,0.06*k,0.),vec3(0.1,0.028,0.18)*k,0.025*k),id+6.)); }
  // head: slightly wide, with ears; hat or hair
  vec3 hp=p-J[0]; vec3 h=vec3(dot(hp,sd),dot(hp,up),dot(hp,fw))/k;
  float head=sdEll(h,vec3(0.335,0.33,0.32)); head=smin(head,sdEll(h-vec3(0.,-0.13,0.03),vec3(0.27,0.2,0.26)),0.08);
  head=min(head,sdEll(vec3(abs(h.x)-0.335,h.y+0.02,h.z),vec3(0.05,0.08,0.06)));
  res=opU(res,vec2(head*k,id));
  float st=fLk[f].w;
  if(st<0.5){ // cap: worn high, so the eyes are free
    float dome=max(sdEll(h-vec3(0.,0.03,-0.015),vec3(0.365,0.36,0.36)),-(h.y-0.2+0.12*h.z));
    vec3 b=h-vec3(0.,0.195,0.29); b.y-=0.32*b.z-0.35*b.x*b.x; float br=max(sdEll(vec3(b.x,b.y*0.3,b.z),vec3(0.265,0.2,0.18)),abs(b.y)-0.018)-0.006;
    res=opU(res,vec2(min(dome,br)*0.8*k,id+3.)); res=opU(res,vec2((length(h-vec3(0.,0.39,-0.015))-0.035)*k,id+3.));
  } else {
    float hr=max(sdEll(h-vec3(0.,0.035,-0.03),vec3(0.37,0.36,0.355)),-(h.y-0.2+0.75*min(max(h.z,-0.25),0.02)));
    if(st<1.5){ hr=smin(hr,sdEll(h-vec3(0.06,0.315,0.17),vec3(0.24,0.09,0.13)),0.05); }                                  // short with a quiff
    else if(st<2.5){ hr=min(hr,sdEll(h-vec3(0.,-0.12,-0.2),vec3(0.34,0.38,0.17))); hr=smin(hr,sdEll(h-vec3(-0.08,0.29,0.18),vec3(0.24,0.085,0.1)),0.05); }  // long
    else if(st>3.5){ // the stranger: a pointed hood and a long cloak
      hr=sdEll(h-vec3(0.,0.02,-0.06),vec3(0.44,0.47,0.44)); hr=smin(hr,sdEll(h-vec3(0.,0.42,-0.16),vec3(0.16,0.2,0.2)),0.12); hr=max(hr,-sdEll(h-vec3(0.,-0.03,0.36),vec3(0.31,0.35,0.42)));
      float ck=sdRC(p,vec3(J[2].x,J[2].y-0.62*k,J[2].z),ch+vec3(0.,0.05*k,0.),0.36*k,0.215*k); float an=atan(dot(p-J[2],sf),dot(p-J[2],fl)); ck+=0.018*k*sin(an*9.)*clamp((ch.y-p.y)/k,0.,1.);
      res=opU(res,vec2(max(ck,-(p.y-J[2].y+0.8*k)),id+1.)); }
    else { hr=min(hr,length(h-vec3(0.,0.42,-0.1))-0.15); }                                                         // bun
    res=opU(res,vec2(hr*0.85*k,id+3.));
  }
  gC=min(gC,res.x); return res;
}
vec3 toon2(float m, vec3 p, out float sp, out float glow){
  sp=0.12; glow=0.; int f=int((m-109.5)/8.); int part=int(m-110.+0.5)-8*f;
  vec3 J0,J1,J2,F; if(f==0){ J0=JA[0]; J1=JA[1]; J2=JA[2]; F=JA[13]; } else if(f==1){ J0=JB[0]; J1=JB[1]; J2=JB[2]; F=JB[13]; } else { int o=(f-2)*14; J0=JC[o]; J1=JC[o+1]; J2=JC[o+2]; F=JC[o+13]; }
  float k=length(J1-J2)/0.74; bool hd=fLk[f].w>3.5&&fLk[f].w<4.5; bool dark=((f==1)&&(p.y<bDark*3.4))||hd;
  vec3 col=part==5?fCol[f*5]:part==6?vec3(0.95):fCol[f*5+(part==0?0:part)];
  vec3 fl=normalize(vec3(F.x,0.,F.z)+vec3(1e-4,0.,0.)); vec3 sf=vec3(fl.z,0.,-fl.x);
  if(part==1){ vec3 c=p-mix(J2,J1,0.6); vec2 u=vec2(dot(c,sf),dot(c,normalize(J1-J2)))/k; float front=dot(c,fl);
    float bd=fLk[f].z; if(front>0.05*k){
      if(bd>0.5&&bd<1.5){ vec2 t=u-vec2(-0.01,0.02); if(t.x>-0.055&&abs(t.y)<0.075*(1.-(t.x+0.055)/0.125)&&t.x<0.07) col=vec3(0.98); }            // red town: a triangle
      if(bd>1.5){ float rr=length(u-vec2(0.,0.02)); if(abs(rr-0.07)<0.017||rr<0.026) col=vec3(0.98); }                                              // pink town: a ring
      if(abs(u.x)<0.006&&u.y<-0.12) col*=0.7; }
    if(bd>1.5&&!(col.r>0.97&&col.g>0.97)) col=mix(vec3(0.42,0.12,0.8),vec3(0.98,0.22,0.42),smoothstep(-0.35,0.3,(p.y-J1.y)/k+0.25));
    if(fract(u.y*1.)<0.) col*=0.9; }
  if(part==0){
    vec3 up=normalize(J0-J1); vec3 sd=normalize(cross(up,F)); up=cross(F,sd); vec3 h=vec3(dot(p-J0,sd),dot(p-J0,up),dot(p-J0,F))/k;
    vec4 e=fEx[f]; vec2 lk=fLk[f].xy; float aa=0.006;
    if(h.z>0.05){
      col=mix(col,col*vec3(1.05,0.72,0.68),0.55*(1.-smoothstep(0.02,0.075,length((vec2(abs(h.x)-0.2,h.y+0.115))*vec2(0.9,1.3)))));      // cheeks
      vec2 c=vec2(abs(h.x)-0.118,h.y-0.015); float sx=sign(h.x); float eo=clamp(e.w,0.04,1.35);
      float ew=length(c/vec2(0.082,0.1*eo))-1.; float lid=1.-smoothstep(-0.02,0.1,ew);
      vec3 ec=vec3(0.99); vec2 pu=vec2(h.x-sx*0.118,h.y-0.015)-lk*vec2(0.032,0.035)-vec2(-sx*0.01,0.);
      float pr=0.05*mix(1.,0.72,smoothstep(1.05,1.3,eo)); ec=mix(ec,vec3(0.03,0.025,0.03),1.-smoothstep(pr-aa,pr+aa,length(pu)));
      ec=mix(ec,vec3(1.),1.-smoothstep(0.012,0.02,length(pu-vec2(0.018,0.022))));
      if(dark){ ec=vec3(1.,0.03,0.02); glow=lid; }
      float rim=(1.-smoothstep(0.05,0.2,ew))-lid; col=mix(col,vec3(0.05,0.035,0.04),clamp(rim,0.,1.)*0.9); col=mix(col,ec,lid);
      // brows: + = angry (inner end down), - = worried
      vec2 b=vec2(abs(h.x)-0.12,h.y-0.147-0.03*max(eo-1.,0.)*3.); b.y-=e.z*0.36*b.x; float bw=max(abs(b.x)-0.078,abs(b.y+1.8*b.x*b.x)-0.019);
      if(!dark) col=mix(col,vec3(0.1,0.06,0.04),1.-smoothstep(-aa,aa,bw));
      // mouth: a curve that opens while he talks
      vec2 mo=vec2(h.x,h.y+0.15); float w=0.085-0.02*e.x+0.02*abs(e.y); float cv=e.y*2.6*(mo.x*mo.x-0.35*w*w); float op=0.006+0.06*e.x;
      float md=max(abs(mo.x)-w,0.)+max(abs(mo.y-cv+0.3*op)-op*sqrt(max(0.,1.-mo.x*mo.x/(w*w))),0.);
      if(!dark){ float mm=1.-smoothstep(0.002,0.009,md); vec3 mc=vec3(0.22,0.03,0.05); if(e.x>0.18){ if(mo.y-cv>op*0.25) mc=vec3(0.97); if(mo.y-cv<-op*0.75) mc=vec3(0.88,0.3,0.34); } col=mix(col,mc,mm); }
    }
  }
  if(part==4) sp=0.35;
  if(dark&&glow<0.01) col=hd?(part==0?vec3(0.004):vec3(0.035,0.032,0.05)):vec3(0.012);
  return col;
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
vec2 flyHouse(vec3 p){
  if(flyP.w<0.01) return vec2(1e9,0.);
  vec3 q=p-flyP.xyz; float bb=length(q)-3.1*flyP.w; if(bb>0.4) return vec2(bb,0.);
  float a=flyR.x, c=cos(a), s=sin(a); q.xz=mat2(c,s,-s,c)*q.xz; a=flyR.y; c=cos(a); s=sin(a); q.yz=mat2(c,-s,s,c)*q.yz; a=flyR.z; c=cos(a); s=sin(a); q.xy=mat2(c,-s,s,c)*q.xy;
  return house(q+vec3(0.,1.7*flyP.w,0.),vec4(0.,0.,flyP.w,0.),int(flyR.w+0.5)%16);
}
float ropeSD(vec3 p){ float d=1e9; for(int i=0;i<7;i++){ if(i>=nR-1) break; d=min(d,sdCap(p,rope[i].xyz,rope[i+1].xyz,rope[i].w)); } return d; }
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

// ---------------------------------------------------------------- real buildings (unlocked goals)
const vec3 PARK_C=vec3(14.,0.,0.);
const vec3 SCHOOL_C=vec3(-14.,0.,-14.);
float sdCylY(vec3 p, float r, float h){ vec2 d=abs(vec2(length(p.xz),p.y))-vec2(r,h); return min(max(d.x,d.y),0.)+length(max(d,0.)); }
vec2 miniTree(vec3 q, float s){
  q/=s;
  float bd=length(q-vec3(0.,1.9,0.))-1.6; if(bd>0.4) return vec2(bd*s,0.);
  vec2 r=vec2(sdCap(q,vec3(0.),vec3(0.,1.3,0.),0.13),12.);
  float lv=length(q-vec3(0.,1.85,0.))-0.8;
  lv=smin(lv,length(q-vec3(0.35,2.35,0.15))-0.58,0.3);
  lv=smin(lv,length(q-vec3(-0.38,2.2,-0.15))-0.55,0.3);
  lv+=0.04*sin(7.*q.x)*sin(7.*q.y)*sin(7.*q.z);
  r=opU(r,vec2(lv*0.8,13.));
  r.x*=s; return r;
}
vec2 bench(vec3 q){   // along x, back rest towards +z
  vec2 r=vec2(sdRBox(q-vec3(0.,0.42,0.),vec3(0.75,0.045,0.2),0.02),65.);
  r=opU(r,vec2(sdRBox(q-vec3(0.,0.74,0.19),vec3(0.75,0.13,0.03),0.02),65.));
  vec3 a=vec3(abs(q.x)-0.6,q.y,q.z);
  r=opU(r,vec2(sdBox(a-vec3(0.,0.2,0.),vec3(0.045,0.2,0.17)),70.));
  r=opU(r,vec2(sdBox(a-vec3(0.,0.6,0.19),vec3(0.035,0.25,0.03)),70.));
  return r;
}
vec2 lampPost(vec3 q){
  vec2 r=vec2(sdCap(q,vec3(0.),vec3(0.,2.2,0.),0.05),70.);
  r=opU(r,vec2(sdCylY(q-vec3(0.,2.12,0.),0.09,0.03),70.));
  r=opU(r,vec2(length(q-vec3(0.,2.32,0.))-0.17,71.));
  return r;
}
vec2 park(vec3 p){
  if(parkP<0.001) return vec2(1e9,0.);
  vec3 q=p-PARK_C;
  float bb=sdBox(q-vec3(0.,1.8,0.),vec3(4.9,2.4,4.9)); if(bb>0.5) return vec2(bb,0.);
  q.y+=(1.-parkP)*3.6;                         // the park rises out of the ground
  // fountain: basin, water, column, upper bowl, jet
  float bas=sdCylY(q-vec3(0.,0.24,0.),1.45,0.24);
  bas=max(bas,-sdCylY(q-vec3(0.,0.5,0.),1.27,0.3));
  vec2 r=vec2(bas-0.02,64.);
  r=opU(r,vec2(sdCylY(q-vec3(0.,0.34,0.),1.28,0.04),63.));
  r=opU(r,vec2(sdCylY(q-vec3(0.,0.85,0.),0.15,0.55),64.));
  float bowl=max(sdCylY(q-vec3(0.,1.42,0.),0.62,0.08),-sdCylY(q-vec3(0.,1.52,0.),0.52,0.08));
  r=opU(r,vec2(bowl-0.015,64.));
  r=opU(r,vec2(sdCylY(q-vec3(0.,1.46,0.),0.53,0.02),63.));
  r=opU(r,vec2(length(q-vec3(0.,1.62,0.))-0.13,64.));
  float jet=sdCap(q,vec3(0.,1.65,0.),vec3(0.,2.15+0.06*sin(time*9.),0.),0.05);
  jet=min(jet,length(q-vec3(0.,2.2+0.06*sin(time*9.),0.))-0.09);
  r=opU(r,vec2(jet,63.));
  // hedge around the park with gaps for the four paths
  float he=sdBox(q-vec3(0.,0.3,0.),vec3(4.55,0.3,4.55));
  he=max(he,-sdBox(q,vec3(4.15,2.,4.15)));
  he=max(he,-sdBox(q,vec3(0.8,2.,9.))); he=max(he,-sdBox(q,vec3(9.,2.,0.8)));
  r=opU(r,vec2(he-0.06+0.03*noise(q.xz*6.+q.y*4.),72.));
  // four corner trees
  r=opU(r,miniTree(vec3(abs(q.x)-3.25,q.y,abs(q.z)-3.25),0.95));
  // benches facing the fountain
  vec3 bq=vec3(abs(q.x)-1.75,q.y,abs(q.z)-3.35);
  r=opU(r,bench(bq));
  // lamp posts at the path entrances
  r=opU(r,lampPost(vec3(abs(q.x)-1.05,q.y,abs(q.z)-3.9)));
  // flower bushes beside the side paths
  vec3 fq=vec3(abs(q.x)-3.55,q.y,abs(q.z)-1.55);
  float fb=length((fq-vec3(0.,0.15,0.))*vec3(1.,1.5,1.))/1.5-0.42;
  fb=smin(fb,length((fq-vec3(0.,0.15,-0.55))*vec3(1.,1.5,1.))/1.5-0.34,0.15);
  r=opU(r,vec2(fb*0.8,73.));
  return r;
}
vec2 school(vec3 p){
  if(schoolP<0.001) return vec2(1e9,0.);
  vec3 q=p-SCHOOL_C;
  float bb=sdBox(q-vec3(0.,3.,0.),vec3(5.,3.4,5.)); if(bb>0.5) return vec2(bb,0.);
  q.y+=(1.-schoolP)*6.6;                       // the school rises out of the ground
  // main building (red brick) with white bands
  vec2 r=vec2(sdBox(q-vec3(0.,1.9,-1.2),vec3(4.2,1.9,2.2)),60.);
  r=opU(r,vec2(sdRBox(q-vec3(0.,3.86,-1.2),vec3(4.35,0.1,2.35),0.02),61.));
  r=opU(r,vec2(sdBox(q-vec3(0.,0.15,-1.2),vec3(4.27,0.15,2.27)),61.));
  r=opU(r,vec2(sdBox(q-vec3(0.,1.95,-1.2),vec3(4.24,0.05,2.24)),61.));
  // gable roof, ridge along x
  { vec3 rq=q-vec3(0.,3.95,-1.2); float w=2.45, hh=1.15, L=sqrt(w*w+hh*hh);
    float sR=(abs(rq.z)*hh+rq.y*w-w*hh)/L; r=opU(r,vec2(max(max(sR,-rq.y),abs(rq.x)-4.45)-0.02,62.)); }
  // entrance tower with pediment roof, clock, door and steps
  r=opU(r,vec2(sdBox(q-vec3(0.,2.65,1.25),vec3(1.15,2.65,0.42)),60.));
  r=opU(r,vec2(sdRBox(q-vec3(0.,5.33,1.25),vec3(1.27,0.1,0.54),0.02),61.));
  { vec3 rq=q-vec3(0.,5.42,1.25); float w=1.3, hh=0.85, L=sqrt(w*w+hh*hh);
    float sR=(abs(rq.x)*hh+rq.y*w-w*hh)/L; r=opU(r,vec2(max(max(sR,-rq.y),abs(rq.z)-0.56)-0.02,62.)); }
  { vec3 cq=q-vec3(0.,4.35,1.69);
    r=opU(r,vec2(max(length(cq.xy)-0.48,abs(cq.z)-0.03),69.));
    r=opU(r,vec2(max(abs(length(cq.xy)-0.5)-0.05,abs(cq.z)-0.06),10.));
    float a1=-time*0.35, a2=-time*2.2;
    float hd=sdCap(cq,vec3(0.,0.,0.05),vec3(0.24*sin(a1),0.24*cos(a1),0.05),0.035);
    hd=min(hd,sdCap(cq,vec3(0.,0.,0.06),vec3(0.38*sin(a2),0.38*cos(a2),0.06),0.025));
    r=opU(r,vec2(hd,9.)); }
  r=opU(r,vec2(sdRBox(q-vec3(0.,0.78,1.68),vec3(0.5,0.78,0.04),0.02),3.));
  r=opU(r,vec2(sdBox(q-vec3(0.,0.8,1.73),vec3(0.015,0.72,0.02)),70.));
  r=opU(r,vec2(sdRBox(q-vec3(0.,1.85,1.69),vec3(0.95,0.22,0.035),0.02),74.));
  r=opU(r,vec2(sdBox(q-vec3(0.,0.07,2.0),vec3(0.95,0.07,0.35)),61.));
  r=opU(r,vec2(sdBox(q-vec3(0.,0.17,1.85),vec3(0.85,0.07,0.2)),61.));
  // tower window
  r=opU(r,vec2(sdRBox(q-vec3(0.,3.0,1.67),vec3(0.36,0.5,0.04),0.02),61.));
  r=opU(r,vec2(sdBox(q-vec3(0.,3.0,1.69),vec3(0.28,0.42,0.04)),4.));
  // front windows: 3 per side, 2 floors
  { float lx=abs(q.x)-2.75; lx-=clamp(floor(lx/0.95+0.5),-1.,1.)*0.95;
    float ly=q.y-1.0; ly-=clamp(floor(ly/1.85+0.5),0.,1.)*1.85;
    vec3 wq=vec3(lx,ly,q.z-1.0);
    r=opU(r,vec2(sdBox(wq,vec3(0.34,0.48,0.05)),61.));
    r=opU(r,vec2(sdBox(wq,vec3(0.27,0.4,0.06)),4.));
    float mu=min(sdBox(wq,vec3(0.27,0.02,0.075)),sdBox(wq,vec3(0.02,0.4,0.075)));
    r=opU(r,vec2(mu,61.));
    r=opU(r,vec2(sdBox(wq-vec3(0.,-0.5,0.05),vec3(0.4,0.04,0.08)),61.)); }
  // side windows (both ends)
  { float lz=q.z+1.2; lz-=clamp(floor(lz/1.3+0.5),-1.,1.)*1.3;
    float ly=q.y-1.0; ly-=clamp(floor(ly/1.85+0.5),0.,1.)*1.85;
    vec3 wq=vec3(abs(q.x)-4.2,ly,lz);
    r=opU(r,vec2(sdBox(wq,vec3(0.05,0.48,0.34)),61.));
    r=opU(r,vec2(sdBox(wq,vec3(0.06,0.4,0.27)),4.)); }
  // bushes along the facade
  r=opU(r,vec2((sdCap(vec3(abs(q.x),q.y,q.z),vec3(1.65,0.2,1.45),vec3(3.95,0.2,1.45),0.32)+0.03*noise(q.xz*7.))*0.9,73.));
  // flag pole with a waving flag
  r=opU(r,vec2(sdCap(q,vec3(3.4,0.,3.4),vec3(3.4,5.4,3.4),0.05),61.));
  r=opU(r,vec2(length(q-vec3(3.4,5.47,3.4))-0.1,10.));
  { vec3 fq=q-vec3(3.95,4.95,3.4); float k=clamp((fq.x+0.55)/1.1,0.,1.);
    fq.z+=0.16*sin(fq.x*4.5-time*7.)*k; fq.y+=0.05*sin(fq.x*3.-time*5.)*k;
    r=opU(r,vec2(sdBox(fq,vec3(0.55,0.34,0.015))*0.8,68.)); }
  // yellow school bus in the yard
  { vec3 sq=q-vec3(-2.35,0.,3.65);
    vec2 bu=vec2(sdRBox(sq-vec3(0.,1.0,0.),vec3(1.75,0.6,0.62),0.16),67.);
    bu=opU(bu,vec2(sdRBox(sq-vec3(-1.95,0.72,0.),vec3(0.35,0.32,0.58),0.1),67.));
    bu=opU(bu,vec2(sdBox(sq-vec3(0.05,1.22,0.),vec3(1.55,0.2,0.63)),4.));
    bu=opU(bu,vec2(sdBox(sq-vec3(0.,0.78,0.),vec3(1.76,0.035,0.635)),9.));
    { float px=sq.x-0.05; px-=clamp(floor(px/0.52+0.5),-3.,3.)*0.52; bu=opU(bu,vec2(sdBox(vec3(px,sq.y-1.22,sq.z),vec3(0.035,0.21,0.64)),67.)); }
    vec3 wh=vec3(abs(sq.x+0.25)-1.05,sq.y-0.3,abs(sq.z)-0.55);
    bu=opU(bu,vec2(max(length(wh.xy)-0.29,abs(wh.z)-0.1),9.));
    r=opU(r,bu); }
  r=opU(r,miniTree(q-vec3(3.95,0.,1.95),0.8));
  r=opU(r,miniTree(q-vec3(-4.0,0.,1.6),0.75));
  return r;
}
const vec3 HALL_C=vec3(14.,0.,-14.);
float sdCyl(vec3 p, float rr, float h){ return max(length(p.xz)-rr, abs(p.y)-h); }
vec2 townhall(vec3 p){
  if(hallP<0.001) return vec2(1e9,0.);
  vec3 q=p-HALL_C-vec3(0.,0.,-1.6);
  float bb=sdBox(q-vec3(0.,4.6,0.),vec3(4.7,5.,3.4)); if(bb>0.5) return vec2(bb,0.);
  q.y+=(1.-hallP)*9.8;
  // stone base and front steps
  vec2 r=vec2(sdBox(q-vec3(0.,0.25,-0.5),vec3(4.3,0.25,2.5)),64.);
  r=opU(r,vec2(sdBox(q-vec3(0.,0.17,2.25),vec3(2.5,0.17,0.35)),64.));
  r=opU(r,vec2(sdBox(q-vec3(0.,0.09,2.75),vec3(2.7,0.09,0.35)),64.));
  // main hall, cornice, flat roof
  r=opU(r,vec2(sdBox(q-vec3(0.,2.1,-0.9),vec3(4.,1.7,1.9)),61.));
  r=opU(r,vec2(sdRBox(q-vec3(0.,3.9,-0.9),vec3(4.2,0.14,2.1),0.03),64.));
  // six columns and the pediment
  { float cx=q.x-clamp(floor(q.x/0.86)+0.5,-2.5,2.5)*0.86; vec3 cq=vec3(cx,q.y-2.,q.z-1.65);
    r=opU(r,vec2(sdCyl(cq,0.17-0.015*cq.y,1.5),61.));
    r=opU(r,vec2(sdBox(cq-vec3(0.,1.45,0.),vec3(0.25,0.08,0.25)),61.));
    r=opU(r,vec2(sdBox(cq-vec3(0.,-1.42,0.),vec3(0.25,0.08,0.25)),61.)); }
  r=opU(r,vec2(sdBox(q-vec3(0.,3.72,1.3),vec3(2.6,0.24,0.62)),61.));
  { vec3 rq=q-vec3(0.,3.96,1.3); float w=2.75, hh=1.15, L=sqrt(w*w+hh*hh);
    float sR=(abs(rq.x)*hh+rq.y*w-w*hh)/L; r=opU(r,vec2(max(max(sR,-rq.y),abs(rq.z)-0.68)-0.02,62.));
    r=opU(r,vec2(max(max(sR+0.17,-rq.y+0.1),abs(rq.z)-0.73),61.));
    r=opU(r,vec2(max(length(rq.xy-vec2(0.,0.45))-0.25,abs(rq.z)-0.78),66.)); }
  // doors and tall windows
  r=opU(r,vec2(sdRBox(q-vec3(0.,1.45,1.0),vec3(0.55,0.95,0.06),0.03),3.));
  r=opU(r,vec2(sdBox(q-vec3(0.,1.45,1.06),vec3(0.015,0.9,0.02)),70.));
  { float wx=abs(q.x); wx-=clamp(floor((wx-1.2)/0.95+0.5),0.,2.)*0.95+1.2; vec3 wq=vec3(wx,q.y-2.2,q.z-1.0);
    r=opU(r,vec2(sdBox(wq,vec3(0.28,0.82,0.04)),64.)); r=opU(r,vec2(sdBox(wq,vec3(0.21,0.75,0.06)),4.)); }
  // drum with pillars, golden dome, spire and flag
  { vec3 dq=q-vec3(0.,4.7,-0.9);
    r=opU(r,vec2(sdCyl(dq,1.35,0.7),61.));
    float an=atan(dq.z,dq.x), k=6.2831853/12.; an=mod(an+0.5*k,k)-0.5*k; float rl=length(dq.xz); vec3 pq=vec3(rl*cos(an)-1.5,dq.y,rl*sin(an));
    r=opU(r,vec2(sdCyl(pq,0.11,0.7),61.));
    r=opU(r,vec2(sdCyl(dq-vec3(0.,0.75,0.),1.68,0.09),64.));
    r=opU(r,vec2(max(length(dq-vec3(0.,0.8,0.))-1.48,-(dq.y-0.8)),66.));
    r=opU(r,vec2(sdCyl(dq-vec3(0.,2.42,0.),0.3,0.24),61.));
    r=opU(r,vec2(length(dq-vec3(0.,2.72,0.))-0.3,66.));
    r=opU(r,vec2(sdCap(dq,vec3(0.,2.9,0.),vec3(0.,4.35,0.),0.04),61.));
    vec3 fq=dq-vec3(0.5,4.05,0.); float kk=clamp((fq.x+0.5),0.,1.); fq.z+=0.14*sin(fq.x*4.5-time*7.)*kk;
    r=opU(r,vec2(sdBox(fq,vec3(0.5,0.28,0.015))*0.8,68.)); }
  return r;
}
vec2 portalSD(vec3 p){
  if(portal.w<0.01) return vec2(1e9,0.);
  float R=portal.z*portal.w; vec3 q=p-vec3(portal.x,portal.z+0.35,portal.y);
  float bb=length(q)-portal.z-0.9; if(bb>0.5) return vec2(bb,0.);
  float rr=length(q.xy); float an=atan(q.y,q.x);
  float w=0.17+0.05*sin(an*9.+time*5.)+0.04*sin(an*5.-time*7.);
  vec2 r=vec2((length(vec2(rr-R,q.z))-w)*0.8,75.);
  return opU(r,vec2(max(rr-R,abs(q.z)-0.03),76.));
}
float sdBox3(vec3 p, vec3 b){ vec3 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.); }
vec2 car(vec3 p, vec4 c){
  vec3 q=p-vec3(c.x,0.,c.y); float bb=length(q)-2.6; if(bb>0.4) return vec2(bb,0.);
  float s=sin(c.z), co=cos(c.z); q.xz=mat2(co,s,-s,co)*q.xz;
  vec2 r=vec2(sdBox3(q-vec3(0.,0.6,0.),vec3(0.72,0.26,1.6))-0.12, 94.+c.w);
  r=opU(r,vec2(sdBox3(q-vec3(0.,1.05,-0.15),vec3(0.6,0.24,0.8))-0.1, 62.));
  vec3 wq=vec3(abs(q.x)-0.8,q.y-0.36,abs(q.z)-1.05);
  r=opU(r,vec2(max(length(wq.yz)-0.34,abs(wq.x)-0.13), 70.));
  return r;
}
vec2 dog(vec3 p, vec4 g){
  vec3 q=p-vec3(g.x,0.,g.y); float bb=length(q)-1.1; if(bb>0.4) return vec2(bb,0.);
  float s=sin(g.z), co=cos(g.z); q.xz=mat2(co,s,-s,co)*q.xz;
  float sw=0.13*sin(g.w);
  float d=sdCap(q,vec3(0.,0.42,-0.26),vec3(0.,0.45,0.24),0.13);
  d=smin(d,length(q-vec3(0.,0.64,0.36))-0.13,0.06);
  d=min(d,sdCap(q,vec3(0.,0.61,0.42),vec3(0.,0.57,0.54),0.06));
  d=min(d,sdCap(q,vec3(0.09,0.38,0.2),vec3(0.09,0.,0.2+sw),0.04));
  d=min(d,sdCap(q,vec3(-0.09,0.38,0.2),vec3(-0.09,0.,0.2-sw),0.04));
  d=min(d,sdCap(q,vec3(0.09,0.38,-0.22),vec3(0.09,0.,-0.22-sw),0.04));
  d=min(d,sdCap(q,vec3(-0.09,0.38,-0.22),vec3(-0.09,0.,-0.22+sw),0.04));
  d=min(d,sdCap(q,vec3(0.,0.5,-0.32),vec3(0.12*sin(g.w*2.),0.72,-0.46),0.03));
  d=min(d,sdCap(q,vec3(0.07,0.72,0.34),vec3(0.11,0.6,0.28),0.035));
  d=min(d,sdCap(q,vec3(-0.07,0.72,0.34),vec3(-0.11,0.6,0.28),0.035));
  return vec2(d,99.);
}
vec2 storyProp(vec3 p, vec4 a, vec4 b){
  float big=a.w>6.5?1.15:a.w<3.5?1.3:a.w<4.5?4.2:a.w<5.5?1.7:0.7; vec3 q=p-a.xyz; float bb=length(q-vec3(0.,a.w>3.5&&a.w<4.5?1.2:0.4,0.)*b.y)-big*b.y; if(bb>0.4) return vec2(bb,0.);
  float c=cos(b.x), s=sin(b.x); q.xz=mat2(c,s,-s,c)*q.xz; q/=b.y; vec2 r=vec2(1e9,0.); float id=200.+10.*a.w;
  if(a.w<1.5){ vec3 k=q-vec3(0.,0.2,0.); float o=sdRBox(k,vec3(0.3,0.2,0.24),0.012); if(b.z>0.02) o=max(o,-sdBox(k-vec3(0.,0.06,0.),vec3(0.27,0.2,0.21))); r=vec2(o,id);
    r=opU(r,vec2(sdBox(k,vec3(0.045,b.z>0.02?0.:0.2035,0.2435)),id+1.)); r=opU(r,vec2(sdBox(k-vec3(0.13,0.03,0.24),vec3(0.09,0.06,0.006)),id+2.));
    if(b.z>0.02) for(int i=0;i<2;i++){ float sg=i==0?1.:-1.; float an=1.9*b.z; vec3 f=k-vec3(sg*0.3,0.2,0.); f.xy=mat2(cos(an),sg*-sin(an),sg*sin(an),cos(an))*f.xy; r=opU(r,vec2(sdBox(f+vec3(sg*0.14,0.,0.),vec3(0.14,0.008,0.23)),id)); } }
  else if(a.w<2.5){ vec3 k=q-vec3(0.,0.85,0.); float an=atan(k.z,k.x); float sc=0.05*abs(sin(an*4.)); float sh=abs(length(k*vec3(1.,1.45,1.)+vec3(0.,0.32,0.))-0.86)-0.012; sh=max(sh,-(k.y+0.02+sc)); r=vec2(sh*0.7,id);
    r=opU(r,vec2(sdCap(q,vec3(0.,-0.12,0.),vec3(0.,1.5,0.),0.016),id+1.)); r=opU(r,vec2(sdCap(q,vec3(0.,-0.14,0.),vec3(0.,0.06,0.),0.036),id+2.)); }
  else if(a.w<3.5){ vec3 k=q-vec3(0.,0.09,0.); r=vec2(sdRBox(k-vec3(0.,0.07,0.),vec3(0.2,0.035,0.17),0.03),id); r=opU(r,vec2(sdRBox(k+vec3(0.,0.06,0.),vec3(0.2,0.03,0.17),0.03),id));
    r=opU(r,vec2(sdRBox(k-vec3(0.,0.02,0.),vec3(0.215+0.012*sin(k.z*50.),0.012,0.185+0.012*sin(k.x*50.)),0.01),id+1.)); r=opU(r,vec2(sdRBox(k+vec3(0.,0.015,0.),vec3(0.2,0.014,0.175),0.01),id+2.)); }
  else if(a.w<4.5){ r=vec2(sdRBox(q-vec3(0.,1.45,0.),vec3(1.05,1.05,3.1),0.22),id); r=opU(r,vec2(sdBox(q-vec3(0.,1.05,0.),vec3(1.065,0.05,3.0)),id+2.));
    { float wz=q.z-clamp(floor(q.z/0.95+0.5),-2.,2.)*0.95; r=opU(r,vec2(sdRBox(vec3(abs(q.x)-1.03,q.y-1.75,wz),vec3(0.035,0.38,0.38),0.03),id+1.)); }
    r=opU(r,vec2(sdRBox(q-vec3(0.,1.75,3.08),vec3(0.85,0.45,0.04),0.03),id+1.)); r=opU(r,vec2(sdRBox(q-vec3(0.,2.28,3.1),vec3(0.55,0.11,0.03),0.02),id+2.));
    vec3 w=vec3(abs(q.x)-0.92,q.y-0.42,abs(q.z)-1.95); r=opU(r,vec2(max(length(w.yz)-0.42,abs(w.x)-0.17),id+2.)); r=opU(r,vec2(max(length(w.yz)-0.2,abs(w.x)-0.18),id+4.));
    r=opU(r,vec2(length(vec3(abs(q.x)-0.7,q.y-0.85,q.z-3.12))-0.13,id+3.)); }
  else if(a.w<5.5){ r=vec2(sdRBox(vec3(q.x,q.y-0.5,mod(q.z+0.3,0.2)-0.1),vec3(1.1,0.03,0.08),0.01),id); r.x=max(r.x,abs(q.z)-0.3); r=opU(r,vec2(max(sdRBox(vec3(q.x,mod(q.y-0.7,0.22)-0.11,q.z+0.34),vec3(1.1,0.085,0.025),0.01),abs(q.y-0.92)-0.23),id)); r=opU(r,vec2(sdBox(vec3(abs(q.x)-0.9,q.y-0.27,q.z),vec3(0.04,0.27,0.28)),id+1.)); r=opU(r,vec2(sdBox(vec3(abs(q.x)-0.9,q.y-0.75,q.z+0.36),vec3(0.04,0.45,0.03)),id+1.)); }
  else if(a.w>7.5){ r=vec2(sdRBox(q-vec3(0.,0.015,0.),vec3(0.27,0.012,0.18),0.008),id); r=opU(r,vec2(sdBox(q-vec3(0.,0.03,0.02),vec3(0.23,0.004,0.11)),id+1.));      // 8: laptop, screen side = +z
    vec3 k=q-vec3(0.,0.03,-0.18); k.yz=mat2(0.966,0.259,-0.259,0.966)*k.yz; k.y-=0.18; r=opU(r,vec2(sdRBox(k,vec3(0.27,0.18,0.006),0.008),id)); r=opU(r,vec2(sdBox(k-vec3(0.,0.,0.013),vec3(0.245,0.155,0.003)),id+2.)); r=opU(r,vec2(max(length(k.xy)-0.045,abs(k.z+0.014)-0.003),id+2.)); }
  else if(a.w>6.5){ r=vec2(sdRBox(q-vec3(0.,0.33,0.),vec3(0.40,0.33,0.40),0.03),id); r=opU(r,vec2(max(length(q.xz)-0.36,abs(q.y-0.70)-0.05),id+1.));        // 7: big red button, open = pressed 0..1
    vec3 k=q-vec3(0.,0.74-0.10*b.z,0.); r=opU(r,vec2(max(length(vec2(max(length(k.xz)-0.22,0.),k.y*0.75))-0.09,-k.y-0.12),id+2.)); }
  else { r=vec2(sdCap(q,vec3(-0.2,0.03,0.),vec3(0.17,0.03,0.),0.026),id); r=opU(r,vec2(sdRC(q,vec3(0.17,0.03,0.),vec3(0.25,0.03,0.),0.024,0.004),id+1.)); }
  r.x*=b.y; return r;
}
vec3 propCol(float m, vec3 p, out float sp){
  int t=int((m-199.5)/10.), k=int(m-200.+0.5)-10*t; sp=0.15; vec3 pal[4]=vec3[4](vec3(0.92,0.12,0.14),vec3(0.98,0.72,0.08),vec3(0.15,0.42,0.95),vec3(0.55,0.25,0.85));
  if(t==1) return k==0?vec3(0.72,0.5,0.29)*(0.93+0.1*noise(p.xy*40.)):k==1?vec3(0.88,0.74,0.5):vec3(0.97);
  if(t==2) return k==0?pal[0]:k==1?vec3(0.6):vec3(0.25,0.14,0.07);
  if(t==3) return k==0?vec3(0.93,0.72,0.42):k==1?vec3(0.36,0.75,0.2):vec3(0.9,0.25,0.18);
  if(t==4){ if(k==1){ sp=0.9; return vec3(0.2,0.3,0.38);} if(k==2) return vec3(0.06); if(k==3) return vec3(1.4,1.3,0.9); if(k==4) return vec3(0.7); sp=0.5; return pal[2]; }
  if(t==5) return k==0?vec3(0.6,0.36,0.17)*(0.85+0.2*noise(vec2(p.x*3.,p.y*30.))):vec3(0.15);
  if(t==7){ if(k==0){ float st=step(0.5,fract((p.x+p.y+p.z)*2.2)); return p.y<0.12||p.y>0.56?vec3(0.13,0.13,0.15):mix(vec3(0.12),vec3(1.0,0.74,0.05),st); } sp=0.7; return k==1?vec3(0.75,0.77,0.8):vec3(1.0,0.04,0.03); }
  if(t==8){ sp=0.4; return k==0?vec3(0.13,0.14,0.17):k==1?vec3(0.04)+0.10*step(0.25,fract(p.x*22.)):vec3(0.25,1.9,0.65); }
  sp=0.6; return k==0?pal[2]:vec3(0.9);
}
vec2 map(vec3 p){
  vec2 r=vec2(p.y,1.); gC=1e9;
  r=opU(r, trees(p));
  // a whole block whose box is farther than the nearest surface so far can't win: skip its houses
  for(int b=0;b<64;b++){ if(b>=nB) break;
    if(sdBox(p-vec3(hblk[b].x,0.5*hrng[b].z,hblk[b].y),vec3(hblk[b].z,0.5*hrng[b].z+0.25,hblk[b].w))>r.x) continue;
    int e=int(hrng[b].y+0.5);
    for(int i=int(hrng[b].x+0.5);i<e;i++) r=opU(r,house(p,houses[i],int(houses[i].w+0.5)%16)); }
  for(int i=0;i<16;i++){ if(i>=nL) break; if(lots[i].z>0.01) r=opU(r,lotSign(p,lots[i])); }
  r=opU(r, park(p));
  r=opU(r, school(p));
  r=opU(r, townhall(p));
  r=opU(r, portalSD(p));
  r=opU(r, flyHouse(p)); if(nR>1){ float rd=ropeSD(p); r=opU(r, vec2(rd,65.)); }
  if(cast2>0.5){ if(visA>0.5) r=opU(r,figure2(p,JA,0)); if(visB>0.5) r=opU(r,figure2(p,JB,1)); }
  else {
  r=opU(r, figure(p,JA,visA,6.,true));
  r=opU(r, figure(p,JB,visB,16.,bCap>0.5)); }
  for(int k=0;k<6;k++){ if(crowdI[k].x<0.5) continue;
    float cb=length(p-JC[k*14+2])-1.6*max(1.,length(JC[k*14+1]-JC[k*14+2])/0.74); if(cb>0.4){ r=opU(r,vec2(cb,0.)); continue; }
    vec3 J[14]; for(int j=0;j<14;j++) J[j]=JC[k*14+j];
    if(cast2>0.5) r=opU(r,figure2(p,J,k+2)); else
    r=opU(r, figure(p,J,1.,80.+2.*crowdI[k].y,false)); }
  for(int i=0;i<8;i++){ if(i>=nCar) break; r=opU(r,car(p,cars[i])); }
  for(int i=0;i<4;i++){ if(i>=nDog) break; r=opU(r,dog(p,dogs[i])); }
  for(int i=0;i<6;i++){ if(prp[i].w<0.5) break; vec2 sp=storyProp(p,prp[i],prq[i]); r=opU(r,sp); if(sp.y>199.5) gC=min(gC,sp.x); }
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
  if(night>0.){ vec3 nc=mix(vec3(0.02,0.025,0.06), vec3(0.005,0.006,0.02), clamp(rd.y*1.5,0.,1.));
    if(rd.y>0.02){ vec2 sg=floor(rd.xz/rd.y*90.); float st=step(0.994,hash(sg)); nc+=vec3(0.9)*st*clamp(rd.y*3.,0.,1.); }
    nc+=vec3(0.9,0.92,1.)*pow(max(dot(rd,normalize(vec3(-0.4,0.35,-0.8))),0.),900.)*3.;
    c=mix(c,nc,night); }
  return c;
}
vec3 albedo(float m, vec3 p, out float sp){
  sp=0.;
  if(m>79.5){
    if(m<91.5){ float k=floor((m-80.+0.25)*0.5); if(mod(floor(m+0.5),2.)>0.5){ vec3 sk[6]=vec3[6](vec3(0.96,0.8,0.66),vec3(0.55,0.36,0.24),vec3(0.86,0.66,0.5),vec3(0.98,0.85,0.72),vec3(0.42,0.27,0.18),vec3(0.8,0.6,0.45));
        sp=0.3; return sk[int(k)]; }
      vec3 pal[6]=vec3[6](vec3(0.9,0.28,0.24),vec3(0.24,0.5,0.92),vec3(0.3,0.76,0.36),vec3(0.98,0.72,0.14),vec3(0.66,0.36,0.88),vec3(0.98,0.52,0.72));
      sp=0.25; return pal[int(k)]; }
    if(m<97.5){ vec3 cp[4]=vec3[4](vec3(0.86,0.12,0.1),vec3(0.12,0.36,0.88),vec3(0.98,0.78,0.1),vec3(0.94,0.94,0.94)); sp=0.8; return cp[int(m-94.+0.5)]; }
    if(m>101.5) return vec3(0.16,0.1,0.06);
    if(m>100.5){ sp=0.4; return vec3(0.1,0.1,0.11); }
    if(m>99.5) return vec3(0.17,0.24,0.42)*(0.9+0.15*noise(p.xy*30.));
    return vec3(0.64,0.42,0.22);
  }
  if(m>59.5){
    if(m<60.5){ vec2 bp=vec2((p.x+p.z)*4.,p.y*8.); bp.x+=0.5*mod(floor(bp.y),2.);
      vec3 bc=vec3(0.74,0.28,0.2)*(0.85+0.25*hash(floor(bp)));
      if(fract(bp.y)<0.13 || fract(bp.x)<0.06) bc=vec3(0.86,0.82,0.76); return bc; }
    if(m<61.5){ sp=0.25; return vec3(0.96,0.94,0.89); }
    if(m<62.5){ sp=0.15; return vec3(0.27,0.32,0.42)*(0.82+0.18*step(0.5,fract(p.y*7.))); }
    if(m<63.5){ sp=1.0; return vec3(0.25,0.6,0.88)*(0.9+0.15*sin(length(p.xz-PARK_C.xz)*12.-time*5.)); }
    if(m<64.5) return vec3(0.8,0.78,0.74)*(0.88+0.12*noise(p.xz*5.+p.y*3.));
    if(m<65.5) return vec3(0.62,0.38,0.19)*(0.9+0.1*noise(p.xz*20.));
    if(m<67.5){ sp=0.55; return vec3(1.0,0.75,0.08); }
    if(m<68.5){ sp=0.1; vec3 fc=vec3(0.98,0.48,0.08); if(abs(fract(p.y*1.5)-0.5)<0.12) fc=vec3(1.,0.98,0.94); return fc; }
    if(m<69.5) return vec3(0.99,0.98,0.93);
    if(m<70.5){ sp=0.6; return vec3(0.16,0.17,0.2); }
    if(m<71.5) return vec3(1.6,1.45,1.0);
    if(m<72.5) return vec3(0.17,0.43,0.15)*(0.85+0.3*noise(p.xz*4.+p.y*3.));
    if(m<73.5){ float n=noise(p.xz*9.+p.y*7.); if(n>0.72) return vec3(0.98,0.42,0.62); if(n<0.16) return vec3(1.,0.86,0.25);
      return vec3(0.2,0.5,0.17)*(0.85+0.3*noise(p.xz*5.)); }
    return vec3(0.1,0.28,0.18);
  }
  if(m<1.5){
    vec3 g=vec3(0.25,0.55,0.18)*(0.7+0.5*fbm(p.xz*0.12))*(0.88+0.2*noise(p.xz*2.5));
    // city: 14m blocks, roads at block edges, sidewalks, 2x2 lots per block
    if(abs(p.x)<roadX && p.z<35.4 && p.z>-49.4){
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
    // unlocked buildings: park lawn + paths, school yard
    { vec2 lp=p.xz-PARK_C.xz;
      if(parkP>0.001 && max(abs(lp.x),abs(lp.y))<4.85){
        float rr=length(lp);
        vec3 pg=vec3(0.3,0.64,0.2)*(0.88+0.12*step(0.5,fract((lp.x+lp.y)*0.35)))*(0.9+0.2*noise(lp*3.));
        bool path=(rr>1.55 && rr<2.35) || ((abs(lp.x)<0.7 || abs(lp.y)<0.7) && rr>2.0);
        if(path) pg=vec3(0.86,0.78,0.6)*(0.9+0.1*noise(lp*8.));
        if(rr<1.55) pg=vec3(0.8,0.78,0.74);
        g=mix(g,pg,smoothstep(0.,0.35,parkP));
      }
      vec2 sp2=p.xz-SCHOOL_C.xz;
      if(schoolP>0.001 && max(abs(sp2.x),abs(sp2.y))<4.85){
        vec3 sg=vec3(0.3,0.6,0.22)*(0.9+0.2*noise(sp2*3.));
        if(sp2.y>1.0 || abs(sp2.x)<1.0){
          sg=vec3(0.8,0.78,0.74)*(0.93+0.07*noise(sp2*5.));
          vec2 tl=abs(fract(sp2*0.8)-0.5); if(min(tl.x,tl.y)<0.02) sg*=0.9;
          float cr=abs(length(sp2-vec2(1.6,3.2))-0.9); if(cr<0.05) sg=vec3(0.98,0.85,0.25);
        }
        g=mix(g,sg,smoothstep(0.,0.35,schoolP));
      }
      vec2 hp2=p.xz-HALL_C.xz;
      if(hallP>0.001 && max(abs(hp2.x),abs(hp2.y))<4.85){
        vec3 hg=vec3(0.78,0.75,0.7)*(0.93+0.07*noise(hp2*5.));
        vec2 tl=abs(fract(hp2*0.7)-0.5); if(min(tl.x,tl.y)<0.02) hg*=0.86;
        if(abs(hp2.x)>3.4 && hp2.y>1.6) hg=vec3(0.3,0.62,0.22)*(0.9+0.2*noise(hp2*3.));
        g=mix(g,hg,smoothstep(0.,0.35,hallP));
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
  if(m<16.5) { sp=0.3; return p.y<bDark*3.4?vec3(0.012):vec3(0.94,0.94,0.96); }
  if(m<17.5) { sp=0.45; return p.y<bDark*3.4?vec3(0.012):vec3(0.96,0.96,0.97); }
  if(m<18.5) return vec3(1.);
  if(m<19.5){ sp=0.2; return p.y<bDark*3.4?vec3(0.012):vec3(0.93,0.16,0.48); }
  if(m<39.5) { sp=0.05; return hcol[int(m-20.+0.5)]; }
  return mix(vec3(0.62,0.2,0.14), hcol[int(m-40.+0.5)]*0.55, 0.3);
}
void main(){
  vec2 uv=(gl_FragCoord.xy-0.5*res)/res.y;
  vec3 fw=normalize(camTgt-camPos); vec3 rt=normalize(cross(fw,vec3(0.,1.,0.))); vec3 up=cross(rt,fw);
  vec3 rd=normalize(uv.x*rt+uv.y*up+fl*fw);
  vec3 ro=camPos;
  float t=0.05, m=-1., ol=1e9, olt=0.;
  for(int i=0;i<220;i++){ vec2 h=map(ro+rd*t); if(gC/t<ol){ ol=gC/t; olt=t; } if(h.x<0.0012*t){ m=h.y; break; } t+=h.x*0.9; if(t>tmax) break; }
  vec3 col;
  if(m<0.){ col=sky(rd); }
  else {
    vec3 p=ro+rd*t; vec3 n=nrm(p); float sp; float eg=0.; vec3 alb=m>199.5?propCol(m,p,sp):m>109.5?toon2(m,p,sp,eg):albedo(m,p,sp);
    float dif=clamp(dot(n,SUN),0.,1.);
    float sh=dif>0.001?shadow(p+n*0.01,SUN):0.;
    float a=ao(p,n);
    vec3 lin=dif*sh*vec3(1.3,1.17,1.0)*1.25;
    lin+=(0.55+0.45*n.y)*vec3(0.5,0.64,0.9)*0.55*a;
    lin+=clamp(dot(n,normalize(vec3(-SUN.x,0.,-SUN.z))),0.,1.)*vec3(0.4,0.35,0.25)*0.22*a;
    if(m>109.5) lin=mix(lin,vec3(1.45,1.38,1.3),m<199.5&&mod(m-109.5,8.)<1.?0.55:0.22);     // characters get their own soft fill light
    lin*=mix(1.,m>109.5?0.2:0.07,night);
    lin+=night*(0.55+0.45*n.y)*vec3(0.22,0.28,0.55)*0.28*a;
    if(abs(glowP.w)>0.001){ vec3 gv=glowP.xyz-p; float gd=length(gv); lin+=abs(glowP.w)*(glowP.w>0.?vec3(1.,0.12,0.06):vec3(1.,0.62,0.27))*(0.35+0.65*clamp(dot(n,gv/gd),0.,1.))/(1.+gd*gd*(glowP.w>0.?0.12:0.16)); }
    if(portal.w>0.01){ vec3 gv=vec3(portal.x,portal.z+0.35,portal.y)-p; float gd=length(gv); lin+=portal.w*vec3(1.,0.18,0.75)*1.5*(0.4+0.6*clamp(dot(n,gv/gd),0.,1.))/(1.+gd*gd*0.05); }
    col=alb*lin;
    // the edge of the darkness burns while it falls off B
    if((m>15.5 && m<17.5 || m>18.5 && m<19.5) && bDark>0.01 && bDark<0.99) col+=vec3(5.,1.1,0.2)*(1.-smoothstep(0.,0.16,abs(p.y-bDark*3.4)));
    if(m>74.5 && m<75.5) col=vec3(3.2,0.5,2.4)*(0.8+0.5*noise(p.xy*3.+time*2.));
    if(m>75.5 && m<76.5){ vec2 q=(p.xy-vec2(portal.x,portal.z+0.35))/(portal.z*portal.w); float rr=length(q), an=atan(q.y,q.x);
      float sw=0.5+0.5*sin(an*3.+rr*9.-time*4.+2.*noise(q*3.+time*0.4));
      col=mix(vec3(0.05,0.,0.1),vec3(1.1,0.1,0.95),sw*sw*smoothstep(0.1,1.,rr))+vec3(0.35,0.05,0.4)*smoothstep(0.6,1.,rr);
      if(portalEyes>0.){ vec2 g=q*vec2(3.2,5.2); g.x+=0.5*mod(floor(g.y),2.); vec2 id=floor(g); float hh=hash(id+3.1);
        vec2 f=fract(g)-0.5-vec2(0.22,0.3)*(vec2(hash(id+9.7),hash(id+5.3))-0.5); f*=1.+0.7*hash(id+1.9);
        if(hh<portalEyes && length((id+0.5)/vec2(3.2,5.2))<0.76){ float bl=step(0.06,fract(time*0.4+hh*7.)); f.x=abs(f.x)-0.15;
          float e=1.-smoothstep(0.085,0.12,length(f*vec2(1.,0.62)/vec2(1.,1.))); col=mix(col,vec3(6.,0.08,0.03),e*bl); } }
    }
    if(m>17.5 && m<18.5) col=vec3(6.,0.06,0.03);
    if(eg>0.01) col=mix(col,vec3(6.,0.06,0.03),eg);
    if(m>117.5 && m<125.5 && bDark>0.01 && bDark<0.99) col+=vec3(5.,1.1,0.2)*(1.-smoothstep(0.,0.13,abs(p.y-bDark*3.4)));
    float wr=length(p.xz-vec2(0.,-14.)); float wl=(wr<wOut.x&&wr>=wOut.y)?0.:1.;
    if(m>3.5 && m<4.5) col+=night*(winK>0.6?vec3(1.,0.55,0.16):vec3(1.,0.7,0.3))*winK*wl;
    if(xmas>0.01){ col+=alb*xmas*wl*night*vec3(1.,0.62,0.34)*0.16*a;
      if(m>39.5 && m<55.5){ vec2 c0=mod(p.xz+7.,14.)-7.; vec2 lh=c0-sign(c0)*2.5; float y=p.y-1.97; vec2 bq=vec2(9.); float id=0.;
        float sl=(abs(lh.x)*1.15+y*1.5-1.725)/1.89;
        if(abs(lh.y)>1.2 && sl>-0.2){ float w=abs(lh.x)*3.6; id=floor(w)+(lh.x>0.?20.:0.); bq=vec2((fract(w)-0.5)/2.86,sl+0.045); }
        else if(y<0.3 && abs(lh.x)>1.1){ float w=lh.y*3.2; id=floor(w)+50.; bq=vec2((fract(w)-0.5)/3.2,y-0.1); }
        float bd2=dot(bq,bq); float ci=mod(id+100.,4.); vec3 bc=ci<0.5?vec3(1.,0.12,0.08):ci<1.5?vec3(1.,0.72,0.12):ci<2.5?vec3(0.12,1.,0.25):vec3(0.2,0.45,1.);
        col+=xmas*wl*bc*(5.*(1.-smoothstep(0.0036,0.0064,bd2))+0.7*exp(-bd2/0.014))*(0.8+0.2*sin(time*5.+id*2.1)); } }
    if(m<1.5 && crack.w>0.){ vec2 q=p.xz-crack.xz; float rr=length(q); float ang=atan(q.y,q.x);
      float ray=abs(sin(ang*4.+noise(q*0.45)*3.5)); float wd=0.16*clamp(1.-rr/crack.w,0.,1.);
      float cm=(1.-smoothstep(wd*0.6,wd,ray))*step(0.3,rr);
      float br=abs(noise(q*0.9+7.)-0.5); cm=max(cm,(1.-smoothstep(0.012,0.025,br))*step(rr,crack.w*0.8));
      cm=max(cm,1.-smoothstep(crack.w*0.1,crack.w*0.1+0.4,rr));
      col=mix(col,vec3(3.,0.3,0.08)*(0.8+0.2*sin(time*9.)),clamp(cm,0.,1.)); }
    vec3 hv=normalize(SUN-rd); col+=sp*pow(clamp(dot(n,hv),0.,1.),48.)*sh*0.9;
    col+=alb*pow(1.-clamp(dot(n,-rd),0.,1.),3.)*0.18*a;
    float fog=1.-exp(-fogk*t*t);
    col=mix(col, sky(rd)*0.95, fog);
  }
  if(cast2>0.5 && m<109.5){ float lw=clamp(0.011/max(olt,0.5),0.0011,0.0034); col=mix(col,vec3(0.012,0.01,0.018),(1.-smoothstep(lw*0.75,lw,ol))*0.95); }     // crisp dark outline
  col*=0.6*mix(1.,0.72,night); col=(col*(2.51*col+0.03))/(col*(2.43*col+0.59)+0.14);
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

def house_blocks(hs):
    """Sort houses by 14-unit city block. Returns houses, block boxes (cx, cz, half x, half z), ranges (first, end, height, 0)."""
    hs = sorted((h for h in hs if h[2] > 0.01), key=lambda h: (round(h[0] / 14), round(h[1] / 14)))
    groups = [list(g) for _, g in itertools.groupby(hs, key=lambda h: (round(h[0] / 14), round(h[1] / 14)))]
    if len(groups) > 64:
        k = math.ceil(len(hs) / 64); groups = [hs[i:i + k] for i in range(0, len(hs), k)]
    blk, rng, i = [], [], 0
    for g in groups:
        x0 = min(h[0] - 1.75 * h[2] for h in g); x1 = max(h[0] + 1.75 * h[2] for h in g)
        z0 = min(h[1] - 1.55 * h[2] for h in g); z1 = max(h[1] + 1.55 * h[2] for h in g)
        blk.append((float(x0 + x1) / 2, float(z0 + z1) / 2, float(x1 - x0) / 2, float(z1 - z0) / 2))
        rng.append((float(i), float(i + len(g)), 3.65 * float(max(h[2] for h in g)), 0.0)); i += len(g)
    return hs, blk, rng

CAST_DEF = [(0.98, 0.8, 0.64), (0.3, 0.6, 0.9), (0.2, 0.25, 0.4), (0.25, 0.15, 0.1), (0.9, 0.9, 0.92)]     # skin, top, trousers, hat/hair, shoes

FXAA = """#version 330
uniform sampler2D t; uniform vec2 r; out vec4 o;
vec3 S(vec2 p){ vec4 c=texture(t,p/r); if(c.a<0.99) c=texelFetch(t,ivec2(clamp(p+vec2(2.,0.),vec2(0.),r-1.)),0); return c.rgb; }
float L(vec3 c){ return dot(c,vec3(0.299,0.587,0.114)); }
void main(){ vec2 p=gl_FragCoord.xy; vec3 m=S(p); float a=L(S(p+vec2(-1,-1))),b=L(S(p+vec2(1,-1))),c=L(S(p+vec2(-1,1))),d=L(S(p+vec2(1,1))),e=L(m);
  float lo=min(e,min(min(a,b),min(c,d))), hi=max(e,max(max(a,b),max(c,d))); o=vec4(m,1.); if(hi-lo<max(0.02,hi*0.06)) return;
  vec2 q=vec2((c+d)-(a+b),(a+c)-(b+d));
  float k=max((a+b+c+d)*0.25*0.125,1./128.), n=1./(min(abs(q.x),abs(q.y))+k); q=clamp(q*n,-6.,6.);
  vec3 A=0.5*(S(p+q*(1./3.-0.5))+S(p+q*(2./3.-0.5))), B=A*0.5+0.25*(S(p-q*0.5)+S(p+q*0.5)); float l=L(B); o=vec4((l<lo||l>hi)?A:B,1.); }"""

class GL:
    def __init__(self):
        self.ctx = moderngl.create_standalone_context(**(dict(backend='egl', libgl='libGL.so.1', libegl='libEGL.so.1') if os.environ.get('GL_EGL') else {}))   # GL_EGL=1: no screen (cloud)
        self.prog = self.ctx.program(vertex_shader=VS, fragment_shader=FS)
        self.prog['HouseBlock'].binding = 0; self.hbuf = self.ctx.buffer(reserve=640 * 16)      # own memory: the uniform registers are full
        vbo = self.ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes())
        self.vbo_ = vbo; self.vao = self.ctx.simple_vertex_array(self.prog, vbo, 'in_pos')
        self.fbo = self.ctx.simple_framebuffer((W, H), components=4)
        self.ss = int(os.environ.get('SSAA', '1'))              # 2 = draw at double size and average: clean edges
        self.set('res', (float(W * self.ss), float(H * self.ss)))
        if self.ss > 1:
            self.big = self.ctx.texture((W * self.ss, H * self.ss), 4); self.big.filter = (moderngl.LINEAR, moderngl.LINEAR); self.bigfbo = self.ctx.framebuffer([self.big])
            self.down = self.ctx.program(vertex_shader=VS, fragment_shader='#version 330\nuniform sampler2D t; uniform vec2 r; out vec4 o; void main(){ o=texture(t,gl_FragCoord.xy/r); }')
            self.down['r'].value = (float(W), float(H)); self.vao2 = self.ctx.simple_vertex_array(self.down, vbo, 'in_pos')
        self.set('hcol', HOUSE_COLS)

    def post(self, tt):                                          # smooth edges (FXAA), no undrawn dots along the clip seam, soft light around lamps and windows
        if getattr(self, 'pt', None) is None or self.pt.size != (W, H):
            self.pt = self.ctx.texture((W, H), 4); self.pt.filter = (moderngl.LINEAR, moderngl.LINEAR); self.pt.repeat_x = self.pt.repeat_y = False; self.ptf = self.ctx.framebuffer([self.pt])
            self.fxp = self.ctx.program(vertex_shader=VS, fragment_shader=FXAA); self.fxp['r'].value = (float(W), float(H)); self.fxv = self.ctx.simple_vertex_array(self.fxp, self.vbo_, 'in_pos')
        self.ptf.use(); self.ptf.clear(0, 0, 0, 0); self.vao.render(moderngl.TRIANGLE_STRIP)
        self.fbo.use(); self.fbo.clear(0, 0, 0, 0); self.pt.use(0); self.fxv.render(moderngl.TRIANGLE_STRIP)
        a = np.frombuffer(self.fbo.read(components=4), np.uint8).reshape(H, W, 4)[::-1].copy()
        y, x = np.nonzero(a[:, :, 3] < 128)                     # the second pass has the same seam
        if len(y): a[y, x] = a[y, np.minimum(x + 2, W - 1)]
        from scipy import ndimage as ND                         # tiny black specks (the renderer's rounding): outlines are long, specks are not
        lu = a[:, :, :3].max(2); lb, n = ND.label(lu < 60, np.ones((3, 3)))
        for i, q in enumerate(ND.find_objects(lb)):
            hh, ww = q[0].stop - q[0].start, q[1].stop - q[1].start
            if hh > 9 or ww > 9: continue
            y0, y1, x0, x1 = max(0, q[0].start - 4), min(H, q[0].stop + 4), max(0, q[1].start - 4), min(W, q[1].stop + 4); ar = a[y0:y1, x0:x1]; m = ND.binary_dilation(lb[y0:y1, x0:x1] == i + 1, iterations=2); ok = ~m
            if ok.any() and np.median(lu[y0:y1, x0:x1][ok]) > 62: iy = ND.distance_transform_edt(m, return_distances=False, return_indices=True); ar[:] = ar[iy[0], iy[1]]
        from PIL import Image, ImageFilter
        sm = np.asarray(Image.fromarray(a[:, :, :3]).resize((W // 6, H // 6), Image.BOX), np.float32); warm = np.clip((sm[:, :, 0] - 205) / 50, 0, 1) * np.clip((sm[:, :, 0] - sm[:, :, 2] - 60) / 60, 0, 1) * np.clip((sm[:, :, 1] - 120) / 50, 0, 1)
        g = Image.fromarray((sm * warm[..., None]).astype(np.uint8)); g = np.asarray(g.filter(ImageFilter.GaussianBlur(H / 6 / 90)), np.float32) * 0.35 + np.asarray(g.filter(ImageFilter.GaussianBlur(H / 6 / 28)), np.float32) * 0.45
        g = np.asarray(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32); f = a[:, :, :3].astype(np.float32)
        a[:, :, :3] = np.clip(255 - (255 - f) * (1 - g / 255), 0, 255).astype(np.uint8); return a

    def set(self, k, v):
        if k in self.prog:
            self.prog[k].value = v

    def render(self, sc, tt):
        bd = sc.get('build', {}); self.set('parkP', float(bd.get('park', 0.0))); self.set('schoolP', float(bd.get('school', 0.0))); self.set('hallP', float(bd.get('townhall', 0.0)))
        self.set('portal', tuple(map(float, sc.get('portal', (0, 0, 0, 0))))); self.set('portalEyes', float(sc.get('portal_eyes', 0.0))); self.set('bCap', float(sc.get('bcap', 0.0)))
        self.set('flyP', tuple(map(float, sc.get('fly', (0, 0, 0, 0))))); self.set('flyR', tuple(map(float, sc.get('fly_rot', (0, 0, 0, 0)))))
        rp = [tuple(map(float, x)) for x in sc.get('rope', [])[:8]]; self.set('nR', len(rp)); self.set('rope', rp + [(0.0,) * 4] * (8 - len(rp)))
        self.set('xmas', float(sc.get('xmas', 0.0))); self.set('wOut', tuple(map(float, sc.get('wout', (0, 0)))))
        self.set('night', float(sc.get('night', 0.0))); self.set('glowP', tuple(map(float, sc.get('glow', (0, 0, 0, 0)))))
        self.set('crack', tuple(map(float, sc.get('crack', (0, 0, 0, 0))))); self.set('bDark', float(sc.get('bdark', 0.0)))
        self.set('winK', float(sc.get('win', 0.55))); self.set('time', tt); self.set('fogk', float(sc.get('fog', 0.00016))); self.set('tmax', float(sc.get('tmax', 160.0)))
        self.set('camPos', tuple(sc['cam'])); self.set('camTgt', tuple(sc['tgt'])); self.set('fl', sc.get('fl', 1.35))
        for key, vk in (('A', 'visA'), ('B', 'visB')):
            j = sc.get(key)
            if j is None:
                self.set(vk, 0.0); self.set('J' + key, [(0.0, -50.0, 0.0)] * 14)
            else:
                self.set(vk, 1.0); self.set('J' + key, [tuple(map(float, x)) for x in j])
        hs = sc.get('houses', [])[:640]
        mx = max([abs(h[0]) for h in hs] + [abs(l[0]) for l in sc.get('lots', [])[:16]] + [0.0])
        self.set('roadX', max(49.4, 14 * round(mx / 14) + 7.4))
        # houses that can't be in the picture (or throw a shadow into it) are not sent to the GPU: close-ups render much faster
        cm = np.array(sc['cam'], float); fw = np.array(sc['tgt'], float) - cm; fw /= np.linalg.norm(fw)
        rt = np.cross(fw, [0, 1, 0]); rt /= np.linalg.norm(rt); tn = 0.5 * W / H / sc.get('fl', 1.35)
        def near(h):
            v = np.array([h[0], 1.5, h[1]]) - cm; dp = v @ fw
            return dp > -16 and abs(v @ rt) < max(dp, 0) * tn + 16
        hs, blk, rng = house_blocks([h for h in hs if near(h)])
        self.set('nB', len(blk)); self.set('hblk', blk + [(0.0,) * 4] * (64 - len(blk))); self.set('hrng', rng + [(0.0,) * 4] * (64 - len(rng)))
        self.set('nH', len(hs)); self.hbuf.write(np.array([tuple(map(float, h)) for h in hs] + [(0.0, 0.0, 0.0, 0.0)] * (640 - len(hs)), 'f4').tobytes()); self.hbuf.bind_to_uniform_block(0)
        cr = sc.get('crowd', [])[:6]
        jc = []; ci = []
        for k in range(6):
            if k < len(cr): jc += [tuple(map(float, x)) for x in cr[k][0]]; ci.append((1.0, float(cr[k][1]), 0.0, 0.0))
            else: jc += [(0.0, -50.0, 0.0)] * 14; ci.append((0.0, 0.0, 0.0, 0.0))
        self.set('JC', jc); self.set('crowdI', ci)
        cs = sc.get('cars', [])[:8]
        self.set('nCar', len(cs)); self.set('cars', [tuple(map(float, x)) for x in cs] + [(0.0, 0.0, 0.0, 0.0)] * (8 - len(cs)))
        ds = sc.get('dogs', [])[:4]
        self.set('nDog', len(ds)); self.set('dogs', [tuple(map(float, x)) for x in ds] + [(0.0, 0.0, 0.0, 0.0)] * (4 - len(ds)))
        ls = sc.get('lots', [])[:16]
        self.set('nL', len(ls)); self.set('lots', [tuple(map(float, l)) for l in ls] + [(0.0, 0.0, 0.0, 0.0)] * (16 - len(ls)))
        pl = [tuple(map(float, x)) for x in sc.get('props', [])[:6]]      # props: (x, y, z, type, heading, scale, open)
        self.set('prp', [x[:4] for x in pl] + [(0.0, 0.0, 0.0, 0.0)] * (6 - len(pl))); self.set('prq', [((x[4:] + (0.0, 1.0, 0.0, 0.0)[len(x) - 4:]) + (0.0,) * 4)[:4] for x in pl] + [(0.0, 1.0, 0.0, 0.0)] * (6 - len(pl)))
        cast = sc.get('cast')
        self.set('cast2', 1.0 if cast else 0.0)
        if cast:                                               # cast: up to 8 dicts for A, B, crowd 0-5
            dv = dict(ex=(0, 0.4, 0, 1), look=(0, 0), badge=0, hair=0, cols=CAST_DEF); cc = [dict(dv, **(cast[i] or {})) if i < len(cast) else dv for i in range(8)]
            self.set('fEx', [tuple(map(float, x['ex'])) for x in cc]); self.set('fLk', [(float(x['look'][0]), float(x['look'][1]), float(x['badge']), float(x['hair'])) for x in cc])
            self.set('fCol', [tuple(map(float, c)) for x in cc for c in x['cols']])
        if sc.get('post') and self.ss == 1: return self.post(tt)
        if self.ss > 1:
            self.bigfbo.use(); self.bigfbo.clear(); self.vao.render(moderngl.TRIANGLE_STRIP)
            self.fbo.use(); self.big.use(0); self.vao2.render(moderngl.TRIANGLE_STRIP)
        else:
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
    if sc.get('mix'):                                  # two worlds in one picture: dict(old=scene, circle=(x, y, r) | x=split) - new inside / right, old outside / left
        m = sc['mix']; img = np.array(img); yy, xx = np.ogrid[:H, :W]
        dd = (m['circle'][2] - np.hypot(xx - m['circle'][0], yy - m['circle'][1])) if 'circle' in m else np.broadcast_to((xx - m['x']) + 14.0 * np.sin(yy * 0.012 + tt * 9), (H, W))
        old = gl().render(m['old'], tt); k = np.clip(dd / 6.0 + 0.5, 0, 1)[..., None]; g = np.exp(-(dd / m.get('edge', 34.0)) ** 2)[..., None]
        img = np.clip(old[:, :, :3] * (1 - k) + img[:, :, :3] * k + g * np.array([255, 130, 245]) * 1.0, 0, 255).astype(np.uint8)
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
    if sc.get('overlay'): sc['overlay'](c, sc, bt, tt)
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
