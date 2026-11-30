"""Schrijf een enkel onderdeel in millimeters, gecentreerd op het P2S-bed."""
import xml.etree.ElementTree as ET
import zipfile


def write_3mf(mesh,path,name):
 ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';ET.register_namespace('',ns)
 root=ET.Element('{'+ns+'}model',unit='millimeter',attrib={'{http://www.w3.org/XML/1998/namespace}lang':'nl-NL'})
 ET.SubElement(root,'{'+ns+'}metadata',name='Title').text=name
 res=ET.SubElement(root,'{'+ns+'}resources');ob=ET.SubElement(res,'{'+ns+'}object',id='1',type='model',name=name)
 me=ET.SubElement(ob,'{'+ns+'}mesh');vs=ET.SubElement(me,'{'+ns+'}vertices');ts=ET.SubElement(me,'{'+ns+'}triangles')
 for v in mesh.vertices:ET.SubElement(vs,'{'+ns+'}vertex',**dict(zip(['x','y','z'],[f'{x:.6f}' for x in v])))
 for f in mesh.faces:ET.SubElement(ts,'{'+ns+'}triangle',**dict(zip(['v1','v2','v3'],map(str,f))))
 build=ET.SubElement(root,'{'+ns+'}build')
 xy=128-mesh.extents[:2]/2
 ET.SubElement(build,'{'+ns+'}item',objectid='1',transform=f'1 0 0 0 1 0 0 0 1 {xy[0]:.6f} {xy[1]:.6f} 0')
 data=ET.tostring(root,encoding='utf-8',xml_declaration=True)
 if path.exists():
  with zipfile.ZipFile(path) as old:
   if old.read('3D/3dmodel.model')==data:return
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel" Target="/3D/3dmodel.model"/></Relationships>')
  z.writestr('3D/3dmodel.model',data)
