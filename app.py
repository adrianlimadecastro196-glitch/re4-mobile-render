<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<title>RE4 Mobile: Rescue Mission (Fan Prototype) - 43 Fases</title>
<style>
  :root{--bg:#05070a;--green:#39ff14;--red:#ff2a2a}
  *{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;user-select:none}
  html,body{height:100%;overflow:hidden;background:var(--bg);font-family:"Courier New",monospace}
  #game{position:fixed;inset:0}
  #ui{position:fixed;inset:0;pointer-events:none}
  .touchzone{position:absolute;top:0;bottom:0;width:50%;pointer-events:auto}
  #tzL{left:0}#tzR{right:0}
  #joyBase{position:absolute;width:120px;height:120px;border:3px solid var(--green);border-radius:50%;background:rgba(0,30,0,.3);display:none}
  #joyStick{position:absolute;width:50px;height:50px;border-radius:50%;background:rgba(57,255,20,.6);display:none}
  .btn{position:absolute;border:3px solid var(--green);border-radius:50%;color:var(--green);font-weight:bold;display:flex;align-items:center;justify-content:center;text-align:center;background:rgba(0,20,0,.35);pointer-events:auto;font-size:13px}
  .btn.fire{border-color:var(--red);color:var(--red)}
  .btn.active{background:rgba(57,255,20,.45)}
  #bAim{width:120px;height:120px;right:150px;bottom:40px}
  #bFire{width:130px;height:130px;right:10px;bottom:70px}
  #bReload{width:90px;height:90px;right:160px;bottom:200px}
  #bHerb{width:90px;height:90px;right:20px;bottom:260px}
  #hud{position:absolute;top:14px;left:14px;right:14px;pointer-events:none}
  #hpWrap{height:22px;background:#2a0000;border:1px solid var(--red);width:260px}
  #hpBar{height:100%;background:#c00;width:100%;transition:width .3s}
  #hpTxt{position:relative;top:-20px;left:4px;color:#fff;font-size:12px;font-weight:bold}
  #stageTxt{color:var(--green);font-size:15px;font-weight:bold;text-shadow:0 0 4px #000}
  #goalTxt{color:var(--red);font-size:13px;font-weight:bold;text-shadow:0 0 4px #000}
  #weaponTxt{color:var(--green);font-size:13px;margin-top:4px}
  #msg{position:absolute;top:40%;left:0;right:0;text-align:center;color:#ffd633;font-size:20px;font-weight:bold;text-shadow:0 0 6px #000;opacity:0;transition:opacity .3s}
  #bossBar{position:absolute;top:60px;left:50%;transform:translateX(-50%);width:70%;max-width:360px;display:none}
  #bossBar .lbl{color:var(--red);font-size:12px;text-align:center;margin-bottom:3px;text-shadow:0 0 4px #000}
  #bossHpWrap{height:14px;background:#2a0000;border:1px solid var(--red)}
  #bossHpBar{height:100%;background:#e22;width:100%}
  #bossCount{color:#ff8a3a;font-size:11px;text-align:center;margin-top:3px;text-shadow:0 0 4px #000}
  #crosshair{position:absolute;top:50%;left:50%;width:36px;height:36px;transform:translate(-50%,-50%);display:none}
  #crosshair div{position:absolute;background:var(--red)}
  #crosshair .h1{left:0;top:16px;width:12px;height:3px}
  #crosshair .h2{right:0;top:16px;width:12px;height:3px}
  #crosshair .v1{top:0;left:16px;width:3px;height:12px}
  #crosshair .v2{bottom:0;left:16px;width:3px;height:12px}
  #startScreen{position:fixed;inset:0;background:#05070a;color:var(--green);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:50;text-align:center;padding:20px}
  #startScreen h1{color:var(--red);font-size:28px;margin-bottom:10px;text-shadow:0 0 8px #500}
  #startScreen p{font-size:13px;max-width:320px;line-height:1.5;margin-bottom:18px;color:#8fdc7a}
  #startBtn{border:2px solid var(--green);color:var(--green);background:transparent;font:bold 16px "Courier New",monospace;padding:14px 30px}
  #gameOverScreen{position:fixed;inset:0;background:rgba(0,0,0,.85);color:var(--red);display:none;flex-direction:column;align-items:center;justify-content:center;z-index:60;text-align:center}
  #gameOverScreen h2{font-size:24px;margin-bottom:14px}
  #restartBtn{border:2px solid var(--red);color:var(--red);background:transparent;font:bold 14px "Courier New",monospace;padding:10px 24px;pointer-events:auto}
</style>
</head>
<body>

<div id="startScreen">
  <h1>RESIDENT EVIL 4 MOBILE<br>RESCUE MISSION</h1>
  <p>Protótipo de fã, não-oficial. Controle Leon S. Kennedy em terceira pessoa por 43 fases até resgatar Ashley. A partir da fase 10, os Ganados assumem o controle de um Tanque de Guerra. Analógico à esquerda para mover, arraste à direita para girar a câmera.</p>
  <button id="startBtn">INICIAR MISSÃO</button>
</div>

<div id="gameOverScreen">
  <h2 id="goText">LEON FOI DERROTADO</h2>
  <button id="restartBtn">REINICIAR FASE</button>
</div>

<div id="game"></div>

<div id="ui">
  <div id="hud">
    <div id="stageTxt">FASE 1 / 43</div>
    <div id="goalTxt">OBJETIVO: SALVE A ASHLEY</div>
    <div id="hpWrap"><div id="hpBar"></div></div>
    <div id="hpTxt">LEON 100/100</div>
    <div id="weaponTxt">HANDGUN 10/40</div>
  </div>
  <div id="bossBar"><div class="lbl" id="bossLbl">FROTA DE TANQUES DO GANADO</div><div id="bossHpWrap"><div id="bossHpBar"></div></div><div id="bossCount">TANQUES RESTANTES: 0</div></div>
  <div id="msg"></div>
  <div id="crosshair"><div class="h1"></div><div class="h2"></div><div class="v1"></div><div class="v2"></div></div>

  <div id="tzL" class="touchzone"></div>
  <div id="tzR" class="touchzone"></div>
  <div id="joyBase"></div>
  <div id="joyStick"></div>
  <div id="bAim" class="btn">MIRAR</div>
  <div id="bFire" class="btn fire">ATIRAR</div>
  <div id="bReload" class="btn">RECARREGAR</div>
  <div id="bHerb" class="btn">ERVA<br>VERDE</div>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
/* ============================================================
   RESIDENT EVIL 4 MOBILE - RESCUE MISSION (fan prototype)
   Motor 3D em Three.js r128. Terceira pessoa, touch controls,
   43 fases proceduralmente geradas, boss Tanque do Ganado
   a partir da fase 10. Arquivo único, sem backend necessário.
   ============================================================ */
(function(){
"use strict";

var TOTAL_STAGES = 43;
var TANK_FROM_STAGE = 10;

var scene, camera, renderer, clock;
var leon, leonMesh, pivot, camYaw=0, camPitch=-0.22, camDist=6.5, camDistTarget=6.5;
var ground, obstacles=[], ashley=null, tanks=[], projectiles=[];
var MAX_TANKS = 5;
var stage=1, hp=100, maxHp=100, weapon='Handgun', ammo=10, reserve=40, aiming=false, dead=false, won=false;
var WEAPONS = {Handgun:{mag:10,dmg:[6,9],range:60}, Magnum:{mag:6,dmg:[35,50],range:90}};
var velocity = new THREE.Vector3();
var keys = {};

var joy = {active:false,id:null,cx:0,cy:0,x:0,y:0,vx:0,vy:0};
var look = {active:false,id:null,lx:0,ly:0};

function $(id){return document.getElementById(id);}

function initThree(){
  scene = new THREE.Scene();
  scene.background = new THREE.Color(0x060a10);
  scene.fog = new THREE.Fog(0x060a10, 20, 70);

  camera = new THREE.PerspectiveCamera(70, window.innerWidth/window.innerHeight, 0.1, 500);
  renderer = new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
  $('game').appendChild(renderer.domElement);

  var amb = new THREE.AmbientLight(0x66707f, 0.9);
  scene.add(amb);
  var dir = new THREE.DirectionalLight(0xffeecc, 0.9);
  dir.position.set(10,20,8);
  scene.add(dir);

  clock = new THREE.Clock();
  window.addEventListener('resize', onResize);
}

function onResize(){
  camera.aspect = window.innerWidth/window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
}

function makeLeon(){
  leon = new THREE.Group();
  var body = new THREE.Mesh(new THREE.CylinderGeometry(0.4,0.4,1.2,10), new THREE.MeshStandardMaterial({color:0x3d2b1a}));
  body.position.y = 1.0;
  var head = new THREE.Mesh(new THREE.SphereGeometry(0.32,12,10), new THREE.MeshStandardMaterial({color:0xd9b38c}));
  head.position.y = 1.85;
  var nose = new THREE.Mesh(new THREE.BoxGeometry(0.12,0.12,0.4), new THREE.MeshStandardMaterial({color:0xc9a076}));
  nose.position.set(0,1.85,-0.3);
  leon.add(body, head, nose);
  leon.position.set(0,0,20);
  scene.add(leon);
}

function makeGround(){
  var g = new THREE.Mesh(new THREE.BoxGeometry(60,1,60), new THREE.MeshStandardMaterial({color:0x16210f}));
  g.position.y = -0.5;
  scene.add(g);
  ground = g;
}

function clearLevel(){
  obstacles.forEach(function(o){ scene.remove(o); });
  obstacles = [];
  if(ashley){ scene.remove(ashley); ashley=null; }
  tanks.forEach(function(t){ scene.remove(t.mesh); });
  tanks = [];
  projectiles.forEach(function(p){ scene.remove(p.mesh); if(p.extra) scene.remove(p.extra); });
  projectiles = [];
}

function tankCountForStage(s){
  if(s < TANK_FROM_STAGE) return 0;
  var n = s - TANK_FROM_STAGE + 1; // fase 10 -> 1, 11 -> 2, 12 -> 3, 13 -> 4, 14+ -> 5
  return Math.max(1, Math.min(MAX_TANKS, n));
}

function makeTankMesh(){
  var g = new THREE.Group();
  var hull = new THREE.Mesh(new THREE.BoxGeometry(3,1,4.6), new THREE.MeshStandardMaterial({color:0x3a4428}));
  hull.position.y = 0.9;
  var turret = new THREE.Mesh(new THREE.BoxGeometry(2,0.8,2.2), new THREE.MeshStandardMaterial({color:0x485232}));
  turret.position.y = 1.7;
  var barrel = new THREE.Mesh(new THREE.CylinderGeometry(0.14,0.14,3,8), new THREE.MeshStandardMaterial({color:0x151515}));
  barrel.rotation.x = Math.PI/2;
  barrel.position.set(0,1.7,-2.2);
  g.add(hull, turret, barrel);
  g.userData.isTank = true;
  return g;
}

function seededRandom(seed){
  var s = seed;
  return function(){ s = (s*9301+49297)%233280; return s/233280; };
}

function buildStage(){
  clearLevel();
  var rnd = seededRandom(stage*7919+13);
  leon.position.set(0,0,18);
  camYaw = 0; camPitch = -0.22;

  var ax = (rnd()*18-9);
  ashley = new THREE.Group();
  var ab = new THREE.Mesh(new THREE.CylinderGeometry(0.3,0.3,1.1,10), new THREE.MeshStandardMaterial({color:0xcc6699}));
  ab.position.y = 0.95;
  var ah = new THREE.Mesh(new THREE.SphereGeometry(0.28,12,10), new THREE.MeshStandardMaterial({color:0xe8c39e}));
  ah.position.y = 1.7;
  ashley.add(ab, ah);
  ashley.position.set(ax, 0, -20);
  scene.add(ashley);

  var count = 4 + Math.floor(stage/3);
  for(var i=0;i<count;i++){
    var w = 1.4+rnd()*1.2, h=1.5+rnd()*3, dpt=1.4+rnd()*1.2;
    var ox = rnd()*34-17, oz = rnd()*30-16;
    if(Math.abs(oz-18)<3 || Math.abs(oz+20)<3) continue;
    var m = new THREE.Mesh(new THREE.BoxGeometry(w,h,dpt), new THREE.MeshStandardMaterial({color:0x2a2e32}));
    m.position.set(ox,h/2,oz);
    scene.add(m);
    obstacles.push(m);
  }

  var tankCount = tankCountForStage(stage);
  if(tankCount > 0){
    var perTankHP = 90 + stage*8;
    for(var ti=0; ti<tankCount; ti++){
      var mesh = makeTankMesh();
      var tx = -15 + rnd()*10;           // X espalhado entre -15 e -5
      var tz = -5 - rnd()*10 - ti*2.2;   // Z espalhado entre -5 e -15, cada um mais atrás
      mesh.position.set(tx, 0, tz);
      scene.add(mesh);
      tanks.push({
        mesh: mesh,
        hp: perTankHP,
        maxHp: perTankHP,
        fireCd: 1.2 + Math.random()*1.5   // cooldown independente por unidade
      });
    }
    if(stage === TANK_FROM_STAGE){
      weapon = 'Magnum'; ammo = 6; reserve += 18;
      showMsg('O TANQUE DO GANADO SURGIU!');
    } else if(tankCount > 1){
      showMsg('FROTA DE ' + tankCount + ' TANQUES AVANÇANDO!');
    }
  }
  hp = Math.min(maxHp, hp+15);
  reserve += 8;
  updateHud();
}

function showMsg(t){
  var m = $('msg');
  m.textContent = t;
  m.style.opacity = 1;
  clearTimeout(showMsg._t);
  showMsg._t = setTimeout(function(){ m.style.opacity = 0; }, 2200);
}

function updateHud(){
  $('stageTxt').textContent = 'FASE ' + stage + ' / ' + TOTAL_STAGES;
  $('hpBar').style.width = Math.max(0,hp)/maxHp*100 + '%';
  $('hpTxt').textContent = 'LEON ' + Math.max(0,hp) + '/' + maxHp;
  $('weaponTxt').textContent = weapon.toUpperCase() + ' ' + ammo + '/' + reserve;
  if(tanks.length){
    var sumHp=0, sumMax=0;
    tanks.forEach(function(t){ sumHp+=Math.max(0,t.hp); sumMax+=t.maxHp; });
    $('bossBar').style.display = 'block';
    $('bossHpBar').style.width = (sumMax>0? sumHp/sumMax*100:0) + '%';
    $('bossCount').textContent = 'TANQUES RESTANTES: ' + tanks.length;
  } else {
    $('bossBar').style.display = 'none';
  }
}

function takeDamage(v){
  if(dead||won) return;
  hp -= v;
  updateHud();
  if(hp<=0){
    dead = true;
    $('goText').textContent = 'LEON FOI DERROTADO';
    $('gameOverScreen').style.display = 'flex';
  }
}

function reachAshley(){
  if(won) return;
  if(stage >= TOTAL_STAGES){
    won = true;
    $('goText').textContent = 'ASHLEY RESGATADA! MISSÃO CUMPRIDA!';
    $('gameOverScreen').style.display = 'flex';
    return;
  }
  stage++;
  showMsg('ASHLEY SALVA! FASE ' + stage);
  buildStage();
}

function fire(){
  if(dead||won) return;
  if(!aiming){ showMsg('MIRE PRIMEIRO'); return; }
  if(ammo<=0){ showMsg('PENTE VAZIO'); return; }
  ammo--; updateHud();
  var raycaster = new THREE.Raycaster();
  raycaster.set(camera.position, camera.getWorldDirection(new THREE.Vector3()));
  var W = WEAPONS[weapon];
  if(tanks.length){
    var meshes = tanks.map(function(t){ return t.mesh; });
    var hits = raycaster.intersectObjects(meshes, true);
    if(hits.length && hits[0].distance < W.range){
      var hitMesh = hits[0].object;
      while(hitMesh.parent && !hitMesh.userData.isTank) hitMesh = hitMesh.parent;
      var target = tanks.find(function(t){ return t.mesh === hitMesh; });
      if(target){
        var dmg = Math.round(W.dmg[0]+Math.random()*(W.dmg[1]-W.dmg[0]));
        target.hp -= dmg;
        showMsg('TANQUE -' + dmg);
        if(target.hp<=0){
          scene.remove(target.mesh);
          tanks.splice(tanks.indexOf(target),1);
          showMsg(tanks.length>0 ? 'TANQUE DESTRUÍDO! RESTAM ' + tanks.length : 'FROTA DE TANQUES DESTRUÍDA!');
        }
        updateHud();
      }
    }
  }
}

function reload(){
  var W = WEAPONS[weapon];
  var need = W.mag - ammo;
  if(need<=0){ showMsg('PENTE CHEIO'); return; }
  if(reserve<=0){ showMsg('SEM MUNIÇÃO'); return; }
  var g = Math.min(need, reserve);
  ammo += g; reserve -= g;
  showMsg('RECARREGADO +' + g);
  updateHud();
}

function spawnMuzzleFlash(from, to){
  // tiro hitscan: o dano ja foi aplicado no instante do disparo (ver updateTanks).
  // isto e so o feedback visual - um traco de luz que dura uma fracao de segundo,
  // rapido demais pra dar tempo do jogador "ver chegando".
  var geom = new THREE.BufferGeometry().setFromPoints([from, to]);
  var line = new THREE.Line(geom, new THREE.LineBasicMaterial({color:0xffcc33}));
  scene.add(line);
  var flash = new THREE.Mesh(new THREE.SphereGeometry(0.3,6,6), new THREE.MeshStandardMaterial({color:0xffee66, emissive:0xffaa00}));
  flash.position.copy(from);
  scene.add(flash);
  projectiles.push({mesh:line, extra:flash, life:0.07});
}

var TANK_SPEED = 6.4; // mais rapido que a corrida do Leon (5.2) - ele nao consegue fugir correndo
var TANK_MELEE_RANGE = 4.2;

function updateTanks(dt){
  for(var i=0;i<tanks.length;i++){
    var t = tanks[i];
    var toLeon = new THREE.Vector3().subVectors(leon.position, t.mesh.position);
    var dist = toLeon.length();
    var ang = Math.atan2(toLeon.x, toLeon.z);
    t.mesh.rotation.y = ang; // mira sempre travada no Leon, mesmo enquanto se reposiciona

    // IA de duplo objetivo: 1) impedir o Leon de alcançar a Ashley 2) cacar e eliminar o Leon
    var moveTarget = leon.position;
    if(ashley){
      var distLeonAshley = leon.position.distanceTo(ashley.position);
      if(dist > 9 && distLeonAshley < dist){
        // o Leon esta mais perto da Ashley do que do tanque: abandona a perseguicao
        // direta e corre pra bloquear a rota entre o Leon e a Ashley
        moveTarget = new THREE.Vector3().lerpVectors(ashley.position, leon.position, 0.4);
      }
      // quando o Leon esta perto o suficiente do tanque, o objetivo vira 100% matar
    }

    if(dist > TANK_MELEE_RANGE){
      var dirN = new THREE.Vector3().subVectors(moveTarget, t.mesh.position).normalize();
      var nx = t.mesh.position.x + dirN.x*TANK_SPEED*dt;
      var nz = t.mesh.position.z + dirN.z*TANK_SPEED*dt;
      var blocked = false;
      for(var oi=0; oi<obstacles.length; oi++){
        var o = obstacles[oi];
        if(Math.abs(nx-o.position.x) < 1.7 && Math.abs(nz-o.position.z) < 1.7){ blocked = true; break; }
      }
      // tanques nunca colidem entre si de forma rigida (evita travar a frota), so com obstaculos do mapa
      if(!blocked){
        t.mesh.position.x = Math.max(-28, Math.min(28, nx));
        t.mesh.position.z = Math.max(-28, Math.min(28, nz));
      }
    }

    t.fireCd -= dt;
    if(t.fireCd<=0){
      if(dist < TANK_MELEE_RANGE){
        takeDamage(18);
        t.fireCd = 0.7; // cadencia rapida no corpo a corpo
      } else {
        // disparo tipo hitscan: aplica o dano no mesmo instante do tiro, sem tempo de voo
        // visivel (so um clarao rapido), alcance ilimitado, sem teto de distancia
        var muzzle = t.mesh.position.clone().add(new THREE.Vector3(0,1.7,0)).add(toLeon.clone().normalize().multiplyScalar(2.6));
        spawnMuzzleFlash(muzzle, leon.position.clone().add(new THREE.Vector3(0,1,0)));
        takeDamage(12 + Math.floor(Math.random()*6));
        t.fireCd = 0.55 + Math.random()*0.35; // cadencia agressiva e independente por tanque
      }
    }
  }
}

function updateProjectiles(dt){
  // so cuida do fade-out do flash visual do tiro hitscan; o dano ja foi aplicado no disparo
  for(var i=projectiles.length-1;i>=0;i--){
    var p = projectiles[i];
    p.life -= dt;
    if(p.life<=0){
      scene.remove(p.mesh);
      if(p.extra) scene.remove(p.extra);
      projectiles.splice(i,1);
    }
  }
}

function useHerb(){
  if(hp>=maxHp){ showMsg('VIDA CHEIA'); return; }
  hp = Math.min(maxHp, hp+35);
  showMsg('ERVA VERDE +35');
  updateHud();
}

function setupTouch(){
  var tzL = $('tzL'), tzR = $('tzR'), jb = $('joyBase'), js = $('joyStick');

  function jbShow(x,y){
    joy.cx=x; joy.cy=y;
    jb.style.left=(x-60)+'px'; jb.style.top=(y-60)+'px'; jb.style.display='block';
    js.style.left=(x-25)+'px'; js.style.top=(y-25)+'px'; js.style.display='block';
  }
  function jbHide(){
    jb.style.display='none'; js.style.display='none';
    joy.vx=0; joy.vy=0; joy.active=false; joy.id=null;
  }

  tzL.addEventListener('touchstart', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      var t = e.changedTouches[i];
      if(!joy.active){
        joy.active=true; joy.id=t.identifier;
        jbShow(t.clientX, t.clientY);
      }
    }
    e.preventDefault();
  }, {passive:false});

  tzL.addEventListener('touchmove', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      var t = e.changedTouches[i];
      if(t.identifier===joy.id){
        var dx=t.clientX-joy.cx, dy=t.clientY-joy.cy;
        var len=Math.sqrt(dx*dx+dy*dy), max=60;
        if(len>max){ dx=dx/len*max; dy=dy/len*max; }
        js.style.left=(joy.cx+dx-25)+'px'; js.style.top=(joy.cy+dy-25)+'px';
        joy.vx=dx/max; joy.vy=dy/max;
      }
    }
    e.preventDefault();
  }, {passive:false});

  tzL.addEventListener('touchend', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      if(e.changedTouches[i].identifier===joy.id) jbHide();
    }
  });

  tzR.addEventListener('touchstart', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      var t=e.changedTouches[i];
      var el = document.elementFromPoint(t.clientX,t.clientY);
      if(el && el.classList && el.classList.contains('btn')) continue;
      if(!look.active){ look.active=true; look.id=t.identifier; look.lx=t.clientX; look.ly=t.clientY; }
    }
    e.preventDefault();
  }, {passive:false});

  tzR.addEventListener('touchmove', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      var t=e.changedTouches[i];
      if(t.identifier===look.id){
        var dx=t.clientX-look.lx, dy=t.clientY-look.ly;
        look.lx=t.clientX; look.ly=t.clientY;
        var s = aiming? 0.0032:0.0052;
        camYaw -= dx*s;
        camPitch = Math.max(-1.0, Math.min(0.6, camPitch - dy*s));
      }
    }
    e.preventDefault();
  }, {passive:false});

  tzR.addEventListener('touchend', function(e){
    for(var i=0;i<e.changedTouches.length;i++){
      if(e.changedTouches[i].identifier===look.id){ look.active=false; look.id=null; }
    }
  });

  function bindBtn(id, onDown, onUp){
    var el = $(id);
    el.addEventListener('touchstart', function(e){ el.classList.add('active'); onDown&&onDown(); e.preventDefault(); e.stopPropagation(); }, {passive:false});
    el.addEventListener('touchend', function(e){ el.classList.remove('active'); onUp&&onUp(); e.stopPropagation(); });
  }
  bindBtn('bAim', function(){ aiming=!aiming; $('crosshair').style.display = aiming?'block':'none'; });
  bindBtn('bFire', fire);
  bindBtn('bReload', reload);
  bindBtn('bHerb', useHerb);

  // teclado para teste em PC
  window.addEventListener('keydown', function(e){ keys[e.code]=true;
    if(e.code==='Space') fire();
    if(e.code==='KeyR') reload();
    if(e.code==='KeyE') useHerb();
    if(e.code==='ShiftLeft'){ aiming=!aiming; $('crosshair').style.display = aiming?'block':'none'; }
  });
  window.addEventListener('keyup', function(e){ keys[e.code]=false; });
  window.addEventListener('mousemove', function(e){
    if(document.pointerLockElement){ camYaw -= e.movementX*0.0028; camPitch = Math.max(-1.0, Math.min(0.6, camPitch - e.movementY*0.0028)); }
  });
}

function updateMovement(dt){
  if(dead||won) return;
  var ix = joy.vx, iy = joy.vy;
  if(keys['ArrowUp']||keys['KeyW']) iy=-1;
  if(keys['ArrowDown']||keys['KeyS']) iy=1;
  if(keys['ArrowLeft']||keys['KeyA']) ix=-1;
  if(keys['ArrowRight']||keys['KeyD']) ix=1;

  var speed = aiming? 2.4:5.2;
  var dir = new THREE.Vector3(ix,0,iy);
  if(dir.lengthSq()>0.001){
    dir.normalize();
    var cosY=Math.cos(camYaw), sinY=Math.sin(camYaw);
    var wx = dir.x*cosY + dir.z*sinY;
    var wz = -dir.x*sinY + dir.z*cosY;
    velocity.x = wx*speed; velocity.z = wz*speed;
    var targetRot = aiming? camYaw : Math.atan2(wx,wz);
    var cur = leon.rotation.y;
    var diff = ((targetRot-cur+Math.PI)%(Math.PI*2))-Math.PI;
    leon.rotation.y = cur + diff*Math.min(1, dt*12);
  } else {
    velocity.x *= 0.8; velocity.z *= 0.8;
    if(aiming){
      var cur2 = leon.rotation.y;
      var diff2 = ((camYaw-cur2+Math.PI)%(Math.PI*2))-Math.PI;
      leon.rotation.y = cur2 + diff2*Math.min(1, dt*12);
    }
  }
  var nx = leon.position.x + velocity.x*dt;
  var nz = leon.position.z + velocity.z*dt;
  nx = Math.max(-27, Math.min(27, nx));
  nz = Math.max(-27, Math.min(27, nz));

  var blocked = false;
  for(var i=0;i<obstacles.length;i++){
    var o = obstacles[i];
    if(Math.abs(nx-o.position.x) < 1.0 && Math.abs(nz-o.position.z) < 1.0){ blocked = true; break; }
  }
  if(!blocked){
    leon.position.x = nx;
    leon.position.z = nz;
  }

  if(ashley && leon.position.distanceTo(ashley.position) < 1.8){
    reachAshley();
  }
}

function updateCamera(dt){
  camDistTarget = aiming? 3.2 : 6.5;
  camDist += (camDistTarget-camDist)*Math.min(1,dt*8);
  var target = leon.position.clone().add(new THREE.Vector3(0,1.5,0));
  var offset = new THREE.Vector3(
    Math.sin(camYaw)*Math.cos(camPitch),
    Math.sin(camPitch)+0.25,
    Math.cos(camYaw)*Math.cos(camPitch)
  ).multiplyScalar(camDist);
  var shoulderSide = aiming? 0.55:0.35;
  var right = new THREE.Vector3(Math.cos(camYaw),0,-Math.sin(camYaw)).multiplyScalar(shoulderSide);
  camera.position.copy(target).add(offset).add(right);
  camera.lookAt(target.clone().add(right.clone().multiplyScalar(0.4)));
}

function animate(){
  requestAnimationFrame(animate);
  var dt = Math.min(0.05, clock.getDelta());
  if(!dead && !won){
    updateMovement(dt);
    updateTanks(dt);
    updateProjectiles(dt);
  }
  updateCamera(dt);
  renderer.render(scene, camera);
}

function restart(){
  dead=false; won=false; hp=maxHp;
  $('gameOverScreen').style.display='none';
  buildStage();
}

function startGame(){
  $('startScreen').style.display='none';
  initThree();
  makeGround();
  makeLeon();
  setupTouch();
  buildStage();
  animate();
}

$('startBtn').addEventListener('click', startGame);
$('restartBtn').addEventListener('click', restart);

})();
</script>
</body>
</html>
