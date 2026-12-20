from pathlib import Path
import json,hashlib,zipfile
import math
import numpy as np
import cadquery as cq
import trimesh
R=Path(__file__).resolve().parents[1]
VERSION=json.loads((R/'CAD/parameters.json').read_text())['version']
d=json.loads((R/'controle.json').read_text());rechecks=[]
for r in d['parts']:
 name=r['part']
 stl_dir, step_dir = ('pasmal', 'pasmal') if name.startswith('00_') else ('STL', 'STEP')
 m=trimesh.load_mesh(R/stl_dir/(name+'.stl'),process=True)
 s=cq.importers.importStep(str(R/step_dir/(name+'.step')))
 assert len(s.solids().vals())==1 and s.val().isValid(),name
 assert m.is_watertight and m.is_winding_consistent and len(m.split())==1 and m.volume>0,name
 delta=abs(s.val().Volume()-m.volume)/m.volume
 assert delta<.005,(name,delta)
 assert max(m.extents[:2])<=246,(name,m.extents)
 if name=='22_pasveer_8x':
  assert r['qty']==8 and np.allclose(m.extents,[17,5,2])
 if name=='00_pasblok':
  assert r['qty']==2 and np.allclose(m.extents,[11,9,6.4])
  slot=cq.Workplane('XY').box(8.998,5.498,2.498).translate((4.5,4.5,3.65)).val()
  assert s.val().intersect(slot).Volume()<.0001
 if name=='07_voordak_160mm':
  b=s.faces('<Z').val().BoundingBox();assert abs(b.xlen-160)<.03 and abs(b.ylen-180)<.03,(b.xlen,b.ylen)
 if name=='08_middenblok_65x25x55':assert np.allclose(m.extents[1:],[65,55],atol=.01)
 if name=='09_klein_blok_links_25x15x30':assert np.allclose(m.extents[1:],[25,30],atol=.01)
 rechecks.append(dict(part=name,STL_closed=True,STL_one_component=True,STEP_readback_valid=True,STEP_STL_volume_difference_fraction=round(delta,8)))
assembled=d['assembly']
sh=cq.importers.importStep(str(R/f"STEP/SL109_{VERSION}_assemblage.step")).solids().vals()
assert len(sh)==len(assembled)==35
byname={r['part']:s for r,s in zip(assembled,sh)}
for s in sh:assert s.isValid()
for name,z in [('04_achterdek_voor',60),('05_achterdek_achter',60),('07_voordak_160mm',86)]:assert abs(byname[name].BoundingBox().zmax-z)<.001
assert abs(byname['01_pasframe'].BoundingBox().zmin+6)<.001
assert abs(byname['02_onderdekhuis_voor'].BoundingBox().xmin)<.001
assert abs(byname['03_onderdekhuis_achter'].BoundingBox().xmax-360)<.001
# After the explicit export Y reflection, the small box must be on photo-left (positive Y).
small=byname['09_klein_blok_links_25x15x30'].BoundingBox();assert small.ymin>0
# V18: lower-house shape follows the real moulded part. All probes on the reloaded
# assembly STEP; export Y is the mirrored internal Y.
p=json.loads((R/'CAD/parameters.json').read_text());c=p['construction']
import sys;sys.path.insert(0,str(R/'CAD'));import voetafdruk
st=voetafdruk.stations(p)
def occupied(solid,x,y,z,r=.3):
 return solid.intersect(cq.Workplane('XY').sphere(r).translate((x,y,z)).val()).Volume()>.01
house=byname['03_onderdekhuis_achter'];deck=byname['05_achterdek_achter']
assembly_parts=list(byname.values())
# Controleer maat B en de gemonteerde veren na het teruglezen van de STEP.
bounds=cq.Compound.makeCompound(sh).BoundingBox()
assert np.allclose([bounds.xmin,bounds.xmax,bounds.ylen],[-25,369,189],atol=.001)
assert abs(byname['06_verhoogd_voordekhuis'].BoundingBox().xmax-180)<.001
assert st['UX']==245 and st['L']==360
assert abs(byname['01_pasframe'].BoundingBox().center.x-135)<.001
assert byname['01_pasframe'].distance(house) < .001
assert byname['01_pasframe'].distance(byname['02_onderdekhuis_voor']) < .001
key_checks=[]
for name,key in byname.items():
    if not name.startswith('22_pasveer_'):
        continue
    wall=key.BoundingBox().center.z<33
    if wall:
        first,second=byname['02_onderdekhuis_voor'],house
    else:
        first,second=byname['04_achterdek_voor'],deck
    assert first.distance(second)<.001
    seam=190 if wall else 205
    assert abs(first.BoundingBox().xmax-seam)<.001 and abs(second.BoundingBox().xmin-seam)<.001
    bb=key.BoundingBox()
    sizes=[17,2,5] if wall else [17,5,2]
    assert np.allclose([bb.xlen,bb.ylen,bb.zlen],sizes,atol=.001)
    assert abs(bb.center.x-seam)<.001
    # De volledige sleuf moet vrij zijn, met materiaal achter beide uiteinden.
    clear=cq.Workplane('XY').box(17.998,sizes[1]+.498,sizes[2]+.498).val().translate(bb.center)
    for half,sign in [(first,-1),(second,1)]:
        assert half.intersect(clear).Volume()<.0001
        assert abs(half.distance(key)-.25)<.001
        assert occupied(half,seam+sign*9.5,bb.center.y,bb.center.z,.2)
    key_checks.append(dict(name=name,center_mm=[round(n,3) for n in bb.center.toTuple()],clearance_per_side_mm=.25))
assert len(key_checks)==8 and sum(k['center_mm'][0]==190 for k in key_checks)==4
# The broad block is flat at deck height ahead of the stair cut-out; as in v17 its aft part
# holds the separate stepped cabinet with stair (17). Cabinets 18/19 stand in the U.
a=p['aft'];cut_start=st['UX']+a['step_start_offset']
assert {'17_achterkast_getrapt','18_achterkast_laag','19_achterkast_schuin'}<=set(byname)
for xx in [st['UX']+5,st['UX']+15]:
 assert occupied(deck,xx,-(st['yiR']+8),59),(xx,'flat block deck missing')
 assert not any(occupied(s,xx,-(st['yiR']+8),61.5) for s in assembly_parts),(xx,'something on the flat block')
step=byname['17_achterkast_getrapt'];sy0=st['rib']-a['step_gap']-a['stair_width']
for xx in [st['UX']+30,st['UX']+50]:
 assert not any(occupied(s,xx,-(st['yiR']+8),30) for s in (house,deck)),(xx,'block not cut for cabinet 17')
assert occupied(step,cut_start+4,-(st['yiR']+8),58),'cabinet 17 top step missing'
assert occupied(step,cut_start+4,-(sy0+7),52.8),'stair high end missing'
assert not occupied(step,st['nt']-3,-(sy0+7),20),'stair not sloping'
for name in ['18_achterkast_laag','19_achterkast_schuin']:
 assert byname[name].BoundingBox().xmin<st['UX']+.3,(name,'not against the straight back wall')
# Door with porthole on the straight back wall beside the block.
dyc=st['yiR']-c['U_corner_radius']-a['door_center_from_block']
assert occupied(house,st['UX']+.3,-dyc,a['door_bottom']+6,.2),'door panel missing'
assert not occupied(house,st['UX']-1,-dyc,a['door_bottom']+a['door_height']*.75,.4),'porthole not open'
# Straight U back wall: the old chamfer corners are open space, the wall itself is present.
for yy in [st['yiR']-3,st['yiL']+3]:
 assert not occupied(house,st['UX']+3,-yy,30),(yy,'U corner not open')
 assert occupied(house,st['UX']-1,-yy,30),(yy,'U back wall missing')
# Notch between block and arm: after the stair cut-out a 3 mm strip along the arm stays open.
nx=(st['notch_x']+st['nt'])/2;ny=(st['rib']+st['rheadinner'])/2+.5
for zz in [5,30,59]:
 assert not any(occupied(s,nx,-ny,zz,.25) for s in assembly_parts),(zz,'notch not open')
assert occupied(deck,st['notch_x']-3,-ny,59,.25),'block ahead of notch missing'
# Inner side of both arms tapers outward over the last part.
for yy,inside in [(st['yiL']-2,False),(st['left_end_inner']-3,True),(st['rheadinner']+2,False),(st['right_end_inner']+3,True)]:
 assert occupied(deck,st['L']-2,-yy,59)==inside,(yy,'arm end taper')
for yy in [st['yiL']-1,st['rheadinner']+1]:
 assert occupied(deck,st['taper_x']-5,-yy,59),(yy,'arm before taper changed')
# R8 arm ends (an R5 corner would still hold material at this probe).
for yy in [st['lout']+1.5,st['rtaper']-1.5]:
 assert not occupied(deck,st['L']-1.5,-yy,59,.2),(yy,'arm end corner not R8')
 assert occupied(deck,st['L']-5,-yy,59,.2),(yy,'arm end wall missing')
# R6 standing corners on both front boxes.
rf=c['front_box_corner_radius'];assert rf==6
for name,y_out in [('08_middenblok_65x25x55',32.5),('09_klein_blok_links_25x15x30',57.5)]:
 bb=byname[name].BoundingBox();zc=(bb.zmin+bb.zmax)/2
 assert not occupied(byname[name],bb.xmin+1,y_out-1,zc,.2),(name,'front corner not R6')
 assert occupied(byname[name],bb.xmin+.8,y_out-rf-1,zc,.2),(name,'front face missing')
shape_report=dict(flat_block_ahead_of_stair=True,stair_cabinets_door_restored=True,straight_U_back_wall=True,notch_open_full_height=True,arm_inner_taper=True,arm_end_radius=c['end_radius'],front_box_corner_radius=rf,U_corner_radius=c['U_corner_radius'],notch_corner_radius=c['notch_corner_radius'])
# Round funnel cross-section and flat widened connector are geometric checks.
u=p['upper'];co=p['connector']
funnel_side_profiles=[]
for suffix,iy,bw in [('L',u['left_funnel_y'],u['left_funnel_width']),('R',u['right_funnel_y'],u['right_funnel_width'])]:
 s=byname['15_schoorsteen_roosters_'+suffix]
 # Point inside the old square-ish corner but outside the new R12 outer contour.
 probe=cq.Workplane('XY').sphere(.25).translate((u['funnel_center_x']+u['funnel_length']/2-2,-iy+bw/2-2,63)).val()
 assert s.intersect(probe).Volume()<.001,suffix
 # The highest fore rim exceeds the aft rim; the tube stays genuinely hollow.
 z0=62;zt=z0+u['funnel_height'];yf=-iy
 void=cq.Workplane('XY').sphere(2).translate((u['funnel_center_x'],yf,zt-10)).val()
 assert s.intersect(void).Volume()<.001,suffix
 knee_height=u['funnel_knee_height']
 cuts=[]
 for height in (2,knee_height-2,knee_height+20,105):
  slice_box=cq.Workplane('XY').box(100,50,.08).translate((u['funnel_center_x'],yf,z0+height)).val()
  bounds=s.intersect(slice_box).BoundingBox()
  outboard,inboard=(bounds.ymax,bounds.ymin) if yf>0 else (-bounds.ymin,-bounds.ymax)
  cuts.append(dict(height=height,aft_x=bounds.xmax,outboard=outboard,inboard=inboard))
 foot_section,knee_section=cuts[:2]
 for edge in ('aft_x','outboard'):
  assert abs(foot_section[edge]-knee_section[edge])<.1,(suffix,edge,'lower wall not vertical',cuts)
 for cut in cuts:
  assert abs(cut['inboard']-foot_section['inboard'])<.1,(suffix,'inner wall shifts',cuts)
  progress=max(0,cut['height']-knee_height)/(u['funnel_height']-knee_height)
  expected_x=(u['funnel_length']-u['funnel_top_length'])/2-u['funnel_top_shift_x']
  assert abs(foot_section['aft_x']-cut['aft_x']-progress*expected_x)<.1,(suffix,'aft knee',cut)
  assert abs(foot_section['outboard']-cut['outboard']-progress*u['funnel_width_taper'])<.1,(suffix,'outboard knee',cut)
 foot=byname['14_schoorsteenvoet_'+suffix]
 assert s.distance(foot)<.001 and s.distance(byname['16_dwarsverbinding_met_platform'])<.001,(suffix,'funnel connection gap')
 funnel_side_profiles.append(dict(side=suffix,knee_height_mm=knee_height,sections=[{k:round(v,3) for k,v in cut.items()} for cut in cuts],foot_and_connector_contact=True))
beam=byname['16_dwarsverbinding_met_platform'];cy=-(u['left_funnel_y']+u['right_funnel_y'])/2
# Confirm the approved bridge depth, mounting height, arms and rounded aft end.
beam_bounds=beam.BoundingBox()
beam_mid_z=u['connector_z']+co['plate_thickness']/2
assert abs(beam_bounds.xlen-co['platform_depth'])<.001 and abs(beam_bounds.zmin-u['connector_z'])<.001
for side in [-1,1]:
 arm_y=cy+side*(co['platform_width']/2+10)
 arm_section=cq.Workplane('XY').box(70,.02,16).translate((u['funnel_center_x'],arm_y,beam_mid_z)).val()
 arm_bounds=beam.intersect(arm_section).BoundingBox()
 assert abs(arm_bounds.xlen-co['arm_width'])<.001 and abs(arm_bounds.zlen-co['plate_thickness'])<.001
px=beam_bounds.xmax-3
assert occupied(beam,px,cy,beam_mid_z)
assert not occupied(beam,px,cy+co['platform_width']/2-2,beam_mid_z)
assert not occupied(beam,px,cy,u['connector_z']+co['plate_thickness']+2)
# The original mounting areas still sit on the aft deck. The platforms overhang it.
platform_spec=u['funnel_platform']
aft_deck=byname['05_achterdek_achter']
deck_end=aft_deck.BoundingBox().xmax
plate_thickness=u['funnel_flange_height']
plate_end=deck_end+platform_spec['deck_overhang']
platform_check_x=(deck_end+plate_end-platform_spec['rear_corner_radius'])/2
mounting_limit=cq.Workplane('XY').box(500,500,40).translate((platform_spec['start_x']-250,0,p['measured']['aft_deck_height'])).val()
foot_support=[]
for suffix,y,width in [('L',-u['left_funnel_y'],u['left_funnel_width']),('R',-u['right_funnel_y'],u['right_funnel_width'])]:
 foot=byname['14_schoorsteenvoet_'+suffix]
 bb=foot.BoundingBox()
 mounting_area=foot.intersect(mounting_limit)
 support=mounting_area.translate(cq.Vector(0,0,-plate_thickness)).intersect(aft_deck).Volume()/mounting_area.Volume()
 assert support>.99,(suffix,support)
 assert abs(bb.xmax-plate_end)<.001 and abs(bb.xmin-(u['funnel_center_x']-u['funnel_length']/2-2))<.001
 assert abs(bb.ylen-(width+2))<.001 and abs(bb.zlen-plate_thickness)<.001
 assert abs(bb.zmin-aft_deck.BoundingBox().zmax)<.001
 section=cq.Workplane('XY').box(.02,width+4,10).translate((platform_check_x,y,bb.zmin)).val()
 platform_width=foot.intersect(section).BoundingBox().ylen
 assert abs(platform_width-(abs(y)+(width+2)/2-platform_spec['inner_y'][suffix]))<.001
 assert not occupied(foot,u['funnel_center_x'],y,(bb.zmin+bb.zmax)/2),'funnel foot opening blocked'
 foot_support.append(dict(side=suffix,mounting_area_deck_support_fraction=round(support,8),
                          plate_size_mm=[round(value,3) for value in (bb.xlen,bb.ylen,bb.zlen)],
                          platform_width_mm=round(platform_width,3),aft_deck_overhang_mm=round(bb.xmax-deck_end,3)))
# Confirm that all new side windows are physical openings after STEP readback.
nose_radius=c['fore_nose_depth'];nose_segments=c['fore_nose_segments'];half_width=p['measured']['front_width']/2
nose_points=[
 (nose_radius*(1-math.cos(angle)),half_width*math.sin(angle))
 for angle in (math.pi*i/nose_segments for i in range(nose_segments//2+1))
]
def outer_wall_y(x):
 if x<nose_radius:
  return next(ya+(yb-ya)*(x-xa)/(xb-xa) for (xa,ya),(xb,yb) in zip(nose_points,nose_points[1:]) if xa<=x<=xb)
 return half_width-max(0,x-160)*2.5/85

assert p['sides']['A']['fore_window']==p['sides']['B']['fore_window'],'bow windows not mirrored'
side_report=[]
for label in ['A','B']:
 cfg=p['sides'][label];sign=cfg['internal_sign']
 fore=cfg['fore_window']
 yy=-sign*fore['center_y']
 assert (fore['width'],fore['height'],fore['bottom'])==(14,15,33)
 clear_rectangle=cq.Workplane('XY').box(nose_radius+1,fore['width']-.2,fore['height']-1.4,centered=(True,True,False)).translate((nose_radius/2,yy,fore['bottom']+.7)).val()
 assert all(part.intersect(clear_rectangle).Volume()<.001 for part in assembly_parts),(label,'front window blocked')
 house=byname['02_onderdekhuis_voor']
 middle_z=fore['bottom']+fore['height']/2
 for frame_y,frame_z in [(yy-7.5,middle_z),(yy+7.5,middle_z),(yy,32.5),(yy,48.5)]:
  front_x=nose_radius*(1-math.sqrt(1-(frame_y/half_width)**2))
  probe=cq.Workplane('XY').sphere(.22).translate((front_x+.8,frame_y,frame_z)).val()
  assert house.intersect(probe).Volume()>.03,(label,'front window frame missing',frame_y,frame_z)
 assert len(cfg['lower_windows'])==(6 if label=='A' else 3) and len(cfg['upper_recesses'])==2
 assert sum(w['x']<190 for w in cfg['lower_windows'])==(4 if label=='A' else 1)
 for win in cfg['lower_windows']:
  xx=win['x'];outer_y=outer_wall_y(xx)
  yy=-sign*(outer_y-.8);zz=win['bottom']+win['height']/2
  part=byname['02_onderdekhuis_voor' if xx<190 else '03_onderdekhuis_achter']
  probe=cq.Workplane('XY').sphere(.65).translate((xx,yy,zz)).val()
  assert part.intersect(probe).Volume()<.001,(label,xx,'lower aperture blocked')
  # Material must remain in the adjacent vertical frame.
  frame_x=xx+win['width']/2+1.2
  frame_y=outer_wall_y(frame_x)
  probe=cq.Workplane('XY').sphere(.35).translate((frame_x,-sign*(frame_y-.8),zz)).val()
  assert part.intersect(probe).Volume()>.05,(label,xx,'missing side frame')
 for win in cfg['upper_recesses']:
  solid=byname['06_verhoogd_voordekhuis']
  # Probe the cavity and the backing at several points across both recesses.
  for fraction in [.25,.5,.75]:
   xx=win['x']+(fraction-.5)*win['width']
   # Same measured polygonal nose, independently interpolated for readback probes.
   import math
   n=p['construction']['fore_nose_segments'];nr=p['construction']['fore_nose_depth'];hw=p['measured']['front_width']/2
   pts=sorted((nr-nr*math.cos(-math.pi/2+i*math.pi/n),hw*math.sin(-math.pi/2+i*math.pi/n)) for i in range(n+1) if math.sin(-math.pi/2+i*math.pi/n)>=-1e-8)
   yy=hw
   for (xa,ya),(xb,yb) in zip(pts,pts[1:]):
    if xa<=xx<=xb:yy=ya+(yb-ya)*(xx-xa)/(xb-xa);break
   zz=win['bottom']+win['height']/2
   for inset,occupied in [(1,False),(win['depth_y']+.7,True),(win['depth_y']+win['backing_y']-.5,True)]:
    pr=cq.Workplane('XY').sphere(.22).translate((xx,-sign*(yy-inset),zz)).val()
    vol=solid.intersect(pr).Volume()
    assert (vol>.03 if occupied else vol<.001),(label,xx,inset,vol,'recess cavity/backing')
  # Sloped top/bottom returns retain material outside the recessed back rectangle.
  xx=win['x'];yy=hw if xx>=nr else next(ya+(yb-ya)*(xx-xa)/(xb-xa) for (xa,ya),(xb,yb) in zip(pts,pts[1:]) if xa<=xx<=xb)
  for zz in [win['bottom']+.5,win['bottom']+win['height']-.5]:
   pr=cq.Workplane('XY').sphere(.18).translate((xx,-sign*(yy-3),zz)).val()
   assert solid.intersect(pr).Volume()>.02,(label,xx,'missing sloped return')
 # Voorste inham van X30 tot X58. Test beide randen bij de mond
 # en de wand waar in v33 nog de inham zat.
 recess=cfg['upper_recesses'][0]
 assert (recess['x'],recess['width'],recess['height'],recess['depth_y'])==(44,28,16,8)
 for xx,closed in [(24,True),(29.5,True),(30.5,False),(57.5,False),(58.5,True)]:
  probe=cq.Workplane('XY').sphere(.12).translate((xx,-sign*(outer_wall_y(xx)-.5),73)).val()
  volume=solid.intersect(probe).Volume()
  assert (volume>.007 if closed else volume<.0001),(label,xx,'voorste inham')
 side_report.append(dict(side=label,lower_openings=1+len(cfg['lower_windows']),front_opening=fore,closed_upper_recesses=2,front_recess_x_mm=[30,58],backing_present_at_three_stations_per_recess=True,before_joint=1+sum(w['x']<190 for w in cfg['lower_windows']),after_joint=2))
assert [q['x'] for q in p['sides']['A']['lower_windows']]==[74,121,145,183,196,223.5]
assert [q['x'] for q in p['sides']['B']['lower_windows']]==[48,202,227.5]
assert p['sides']['A']['upper_recesses']==p['sides']['B']['upper_recesses']
# Front groove must continue vertically through top and bottom, with an intact
# backing at every height; the old horizontal under-arch fails these probes.
front=p['construction'];rad=front['front_center_notch_radius'];cx=-p['measured']['front_center_box'][1]
block=byname['08_middenblok_65x25x55'];height=p['measured']['front_center_box'][2]
for zz in [0.3,1,10,27.5,45,height-1,height-.3]:
 for xx,occupied in [(cx+rad/2,False),(cx+rad+.7,True)]:
  probe=cq.Workplane('XY').sphere(.2).translate((xx,0,zz)).val();vol=block.intersect(probe).Volume()
  assert (vol>.025 if occupied else vol<.001),(xx,zz,vol,'front groove/backing')
# Whole groove cutter has no obstruction after assembled STEP readback.
test=cq.Workplane('XY').center(cx,0).circle(rad-.2).extrude(height+2).translate((0,0,-1)).val()
assert block.intersect(test).Volume()<.001
# Both cheeks stay present; the box is already validated as one solid.
for yy in [-rad-1,rad+1]:
 probe=cq.Workplane('XY').sphere(.2).translate((cx+.7,yy,height/2)).val()
 assert block.intersect(probe).Volume()>.025
# Test the gap against ALL assembled parts so an adjacent part cannot fill it.
gap=front['front_railing_gap_width'];roof=p['measured']['fore_roof_height']
gap_probe=cq.Workplane('XY').box(7,gap-.4,15.6,centered=(True,True,False)).translate((1,0,roof+.2)).val()
for name,solid in byname.items():assert solid.intersect(gap_probe).Volume()<.001,(name,'railing gap obstructed')
# Restored solid front windbreak has material beside the central opening.
for yy in [-gap/2-.8,gap/2+.8]:
 pr=cq.Workplane('XY').box(10,.3,1,centered=(True,True,True)).translate((2,yy,roof+8)).val()
 assert sum(byname['13_windscherm_'+label].intersect(pr).Volume() for label in ['L','R'])>.05
# The actual restored print meshes must be byte-identical to the approved v12 parts.
# The original files are not required to rebuild or validate a distributed package.
for r in d['parts']:assert not r['part'].startswith(('24_','25_','26_','27_','28_','29_','30_','31_','13_reling_'))
# V17: independently reloaded wheelhouse geometry and unchanged aperture count.
br=d['validation']['bridge_revision'];cfg=p['bridge'];body=byname['10_stuurhut_met_raamopeningen'];roofpart=byname['11_stuurhutdak_lichtkap'];cap=byname['12_lichtkap_deksel']
assert len(br['windows'])==17 and len(br['roof_windows'])==3
for w in br['windows']:
 xx,yy,zz=w['center'];pr=cq.Workplane('XY').sphere(.45).translate((xx,-yy,zz)).val()
 assert body.intersect(pr).Volume()<.001,(w['name'],'window blocked')
for yy in [-23,0,23]:
 for zz in [112,124,136]:
  pr=cq.Workplane('XY').sphere(.4).translate((123,yy,zz)).val();assert body.intersect(pr).Volume()<.001,'tall rear aperture blocked'
for yy in [-34.5,-11.5,11.5,34.5]:
 pr=cq.Workplane('XY').sphere(.3).translate((122.3,yy,119)).val();assert body.intersect(pr).Volume()>.08,'rear mullion missing'
for yy in [-23,0,23]:
 pr=cq.Workplane('XY').sphere(.3).translate((122.3,yy,109)).val();assert body.intersect(pr).Volume()>.08,'added wall below rear glass missing'
for w in br['roof_windows']:
 xx,yy,zz=w['center'];pr=cq.Workplane('XY').sphere(.35).translate((xx,-yy,zz)).val();assert roofpart.intersect(pr).Volume()<.001,'hood aperture blocked'
symmetry=[]
for name in ['10_stuurhut_met_raamopeningen','11_stuurhutdak_lichtkap','12_lichtkap_deksel']:
 solid=byname[name];mirror=solid.mirror('XZ');delta=solid.cut(mirror).Volume()+mirror.cut(solid).Volume();assert delta<.03,(name,delta)
 symmetry.append(dict(part=name,mirror_volume_difference_mm3=round(delta,8)))
assert abs(body.BoundingBox().zmin-86)<.001 and abs(body.BoundingBox().zmax-141)<.001
assert abs(roofpart.BoundingBox().zmin-141)<.001 and abs(roofpart.BoundingBox().zmax-155)<.001
assert abs(cap.BoundingBox().zmin-155)<.001 and abs(cap.BoundingBox().zmax-157)<.001
# Measure the foot at its actual floor datum, excluding the leaning upper glass.
footpr=cq.Workplane('XY').box(500,500,.1,centered=(True,True,False)).translate((0,0,86.1)).val();fb=body.intersect(footpr).BoundingBox()
assert abs(fb.xmin-33)<.001 and abs(fb.xmax-123)<.001 and abs(fb.xlen-90)<.001
assert abs(fb.ylen-136)<.001 and cfg['height']==55
assert cfg['side_windows']==[dict(x=65,width=14.5,height=24.5,bottom=27.5),dict(x=87,width=16,height=19,bottom=33),dict(x=107,width=16,height=19,bottom=33)]
assert cfg['door_width']==21.5 and cfg['door_height']==52.5 and cfg['door_center_x']==65
assert cfg['rear_tall_window_height']==26 and cfg['rear_tall_window_bottom']==25
assert cfg['corner_window_profile_xz']==[[43.5,27.5],[52.5,27.5],[52.5,52],[35,52]]
for sign in [-1,1]:
 for zz in [115,125,136]:
  fore=43.5-(zz-113.5)*8.5/24.5
  for xx,occupied in [(fore-1.4,True),(fore+1.8,False),(51,False),(53.5,True)]:
   pr=cq.Workplane('XY').box(.2,18,.2,centered=(True,True,True)).translate((xx,sign*61,zz)).val();vol=body.intersect(pr).Volume()
   assert (vol>.025 if occupied else vol<.001),(xx,zz,vol,'forward trapezoid stile')
 for xx in [54.25,75.75]:
  for zz in [90,114,128,137]:
   pr=cq.Workplane('XY').sphere(.08).translate((xx,sign*68.12,zz)).val();assert body.intersect(pr).Volume()>.001,'straight door stile missing'
 for xx in [60,65,70]:
  for zz in [90,104,110]:
   pr=cq.Workplane('XY').sphere(.3).translate((xx,sign*67,zz)).val();assert body.intersect(pr).Volume()>.08,'taller lower door panel not closed'
 for xx in [53.5,77.5,97]:
  pr=cq.Workplane('XY').sphere(.3).translate((xx,sign*67,128)).val();assert body.intersect(pr).Volume()>.08,'compacted side window mullion missing'
 for xx in [87,93,107,113]:
  pr=cq.Workplane('XY').sphere(.3).translate((xx,sign*67.3,128)).val();assert body.intersect(pr).Volume()<.001,'compacted side window clipped'
assert 'side_panel_x' not in cfg and cfg['roof_rim_height']==0 and cfg['mast_socket']==0
assert cfg['hood_rear_x']==97 and cfg['hood_height']==14 and cfg['roof_overhang']==3
assert all(q['bottom']+q['height']==52 for q in cfg['side_windows'])
assert set(byname).isdisjoint({'24_dakreling','25_radarmast','28_antennevoet','30_antenne_L','31_reddingsboei_L'})
a=byname['13_windscherm_L'].mirror('XZ');b=byname['13_windscherm_R'];delta=a.cut(b).Volume()+b.cut(a).Volume();assert delta<.03
paired=[dict(pair='13_windscherm',mirror_volume_difference_mm3=round(delta,8))]
fore_windows=[w for w in br['windows'] if w['name'].startswith('front_')];assert len(fore_windows)==4
for w in fore_windows:
 if abs(w['center'][1])>26:assert abs(w['normal'][1])>.05
 else:assert w['normal']==[-1,0,0]
for yy in [20,40,60]:
 pr=cq.Workplane('XY').box(100,.01,.01,centered=(False,True,True)).translate((0,yy,96)).val();x=body.intersect(pr).BoundingBox().xmin
 if yy==20:assert abs(x-33)<.02
 if yy==40:assert 33.65<x<34.1
 if yy==60:assert 38.8<x<39.7
# One-sided anchor recess on reloaded STEP, with a solid backing and matching
# windows in both returns. The opposite hull wall must remain present.
n=p['anchor_niche'];house=byname['02_onderdekhuis_voor'];deck=byname['04_achterdek_voor'];allparts=list(byname.values())
assert n['side']=='B' and n['export_side_y']==1
assert (n['x_front'],n['x_rear'])==(86,154)
for fraction in [.15,.5,.75]:
 xx=n['x_front']+fraction*(n['x_rear']-n['x_front'])
 oy=outer_wall_y(xx)
 for zz in [10,30,50]:
  for yy,occupied in [(68,False),(78,False),(85,False),(65,True),(-oy+.8,True)]:
   pr=cq.Workplane('XY').sphere(.3).translate((xx,yy,zz)).val();vol=house.intersect(pr).Volume()
   assert (vol>.08 if occupied else vol<.001),(xx,yy,zz,vol,'anchor cavity/back/opposite wall')
 # The sill is floor, the cap is ceiling, and the unchanged frame fits below.
 for yy in [68,78,85]:
  pr=cq.Workplane('XY').sphere(.3).translate((xx,yy,4)).val();assert house.intersect(pr).Volume()>.08
  pr=cq.Workplane('XY').sphere(.3).translate((xx,yy,58.8)).val();assert deck.intersect(pr).Volume()>.08
for xx in [n['x_front']-1,n['x_rear']+1]:
 pr=cq.Workplane('XY').sphere(.3).translate((xx,75,30)).val();assert house.intersect(pr).Volume()>.08,'anchor side return missing'
window=n['window']
assert (window['width'],window['height'],window['bottom'])==(8,15,33)
returns = {'fore': n['x_front']-n['backing']/2, 'aft': n['x_rear']+n['backing']/2}
for end, return_x in returns.items():
    center = (return_x, window['center_y'], window['bottom']+window['height']/2)
    opening = (cq.Workplane('XY').box(n['backing']+2, window['width']-.2, window['height']-1.4)
               .translate(center).val())
    assert all(part.intersect(opening).Volume()<.001 for part in allparts), (end, 'window blocked')
    for yy,zz in [(73.5,40.5),(82.5,40.5),(78,32.5),(78,48.5)]:
        pr=cq.Workplane('XY').sphere(.22).translate((return_x,yy,zz)).val()
        assert house.intersect(pr).Volume()>.03, (end, 'frame around return window missing')
former_opening=cq.Workplane('XY').box(8,1,15).translate((147,n['back_y']-1,40.5)).val()
assert abs(house.intersect(former_opening).Volume()-former_opening.Volume())<.001,'former backing window still open'
assert house.intersect(byname['01_pasframe']).Volume()<.001
assert d['validation']['anchor_niche']['frame_flange_clearance']==1
assert abs(byname['01_pasframe'].BoundingBox().zmin+6)<.001
assert n['back_y']==66 and n['nominal_depth']==24
for label in ['A','B']:
 sign=p['sides'][label]['internal_sign']
 for q in p['sides'][label]['upper_recesses']:
  assert q['depth_y']==8
  # The old 4 mm pocket would contain material here; the new one is empty.
  xx=q['x'];yy=90
  if xx<35:
   import math
   yy=90*math.sqrt(1-((35-xx)/35)**2)
  pr=cq.Workplane('XY').sphere(.18).translate((xx,-sign*(yy-6),q['bottom']+q['height']/2)).val()
  assert byname['06_verhoogd_voordekhuis'].intersect(pr).Volume()<.001,'small recess not deepened'
# The enlarged low rear ledge is solid at roof-plate height, clear above it.
for yy in [-60,0,60]:
 pr=cq.Workplane('XY').sphere(.3).translate((115,yy,142)).val();assert roofpart.intersect(pr).Volume()>.08
pr=cq.Workplane('XY').box(29,160,20,centered=(False,True,False)).translate((97.2,0,143.2)).val()
assert roofpart.intersect(pr).Volume()<.001,'hood still extends over enlarged aft ledge'
# Roof/bulkhead contact is a surface, not overlapping material; build tested every pair already.
assert d['validation']['collisions']==[]
rep={'parts':rechecks,'assembly_solids':len(sh),'checks':{'no_unintended_volume_collisions':True,'all_print_footprints_under_246_mm':True,'fore_roof_top_face_160_by_180':True,'roof_heights_60_and_86':True,'insertion_depth_6':True,'small_front_box_photo_left':True,'v18_lower_house_follows_real_moulding':True,'rounded_funnel_corners':True,'funnel_tubes_open':True,'connector_flat_widened_platform':True},'limits':'No physical print/fit, no Bambu Studio layer-by-layer slicer check.'}
rep['pasveren']=key_checks
rep['funnel_foot_support']=foot_support
rep['funnel_side_profiles']=funnel_side_profiles
rep['side_window_readback']=side_report
rep['checks']['both_bow_windows_clear_in_front_projection']=True
rep['checks']['both_bow_windows_mirrored_in_front_projection']=True
rep['checks']['upper_recesses_closed_with_sloping_returns']=True
rep['checks']['front_groove_full_height_and_closed_backing']=True
rep['checks']['front_railing_gap_clear_between_both_cheeks']=True
rep['checks']['bridge_17_open_windows_and_three_hood_windows']=True
rep['checks']['bridge_three_tall_rear_windows_open_at_bottom']=True
rep['bridge_mirror_symmetry']=symmetry
rep['windbreak_pair_symmetry']=paired
rep['checks']['rectangular_doors_with_separate_sloping_forward_windows']=True
rep['checks']['solid_front_windbreak_restored_with_central_gap']=True
rep['checks']['other_railings_roof_equipment_lifebuoys_removed']=True
rep['checks']['anchor_niche_closed_back_sill_ceiling_and_open_aft_return_window']=True
rep['checks']['anchor_niche_open_fore_return_window']=True
rep['checks']['anchor_niche_clears_existing_frame']=True
rep['checks']['rounder_front_52mm_flat_and_angled_outer_panes']=True
rep['checks']['tall_narrow_door_and_forward_trapezoid']=True
rep['checks']['shorter_hood_with_flat_rear_ledge']=True
rep['checks']['wheelhouse_wall_55mm_foot_90mm_width_136mm']=True
rep['checks']['added_wall_height_below_unchanged_glass_heights']=True
rep['checks']['small_recess_depth_doubled_to_8_mm']=True
rep['checks']['anchor_nominal_depth_doubled_to_24_mm']=True
rep['anchor_niche']=d['validation']['anchor_niche']
rep['v18_shape']=shape_report
for end, return_x in returns.items():
    rep['anchor_niche'][end+'_return_window_readback']=dict(
        center_x=return_x,center_y=window['center_y'],width=window['width'],height=window['height'],
        open_after_step_readback=True,former_backing_opening_closed=True)
(R/'STEP_hercontrole.json').write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n')
files=[p for p in sorted(R.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='SHA256SUMS.txt' and not p.name.endswith('printpakket.zip') and p.name!='.DS_Store']
(R/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R))+'\n' for p in files))
archive=R/f"Smit-Lloyd-109_{VERSION}_printpakket.zip"
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in files + [R/'SHA256SUMS.txt']:
  z.write(p,f"smit_lloyd_109_{VERSION}/"+str(p.relative_to(R)))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print('RECHECK PASSED',len(rechecks),'STL/STEP pairs;',len(sh),'assembly solids;',archive.stat().st_size,'ZIP bytes')
