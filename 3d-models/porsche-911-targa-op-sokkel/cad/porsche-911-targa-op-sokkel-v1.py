"""Bouw het vitrinemodel uit de v7-printdelen van de 911 Targa. Alle maten in mm."""
import sys
from base64 import b64encode
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
import json
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as mf
from scipy import ndimage as ndi
from vtkmodules.vtkCommonDataModel import vtkPolyData, vtkCellArray
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkImagingStencil import vtkPolyDataToImageStencil, vtkImageStencilToImage
from vtkmodules.util.numpy_support import numpy_to_vtk, vtk_to_numpy, numpy_to_vtkIdTypeArray

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent / 'porsche-911-targa-1971'
sys.path.insert(0, str(ROOT / 'cad/printbouw'))
from bestanden import export_print

# Vast raster voor de carrosserie van 406,77 mm. Coördinaten in volgorde Z, Y, X.
# De doorsneden hieronder gebruiken indices van dit raster bij een stap van 0,1 mm.

PITCH=.1
SCALE=100/406.77
X=np.arange(-540,510)*PITCH
Y=np.arange(-220,221)*PITCH
Z=np.arange(-12,336)*PITCH


def scan(part):
    """Herstel de montagepositie uit de printstand en vul de gesloten driehoeksmesh."""
    s=trimesh.load_mesh(ROOT/'print'/'stl'/(part['name']+'.stl'))
    pts=(s.vertices + part['rotated_origin_mm']) @ trimesh.transformations.euler_matrix(*np.radians(-np.array(part['assembly_to_bed_rotation_deg'])))[:3,:3].T
    points=vtkPoints()
    points.SetData(numpy_to_vtk(pts*SCALE,deep=True))
    cells=vtkCellArray()
    cells.SetData(3,numpy_to_vtkIdTypeArray(s.faces.astype(np.int64).ravel(),deep=True))
    poly=vtkPolyData()
    poly.SetPoints(points)
    poly.SetPolys(cells)
    st=vtkPolyDataToImageStencil()
    st.SetInputData(poly)
    st.SetOutputOrigin(X[0],Y[0],Z[0])
    st.SetOutputSpacing(PITCH,PITCH,PITCH)
    st.SetOutputWholeExtent(0,len(X)-1,0,len(Y)-1,0,len(Z)-1)
    fill=vtkImageStencilToImage()
    fill.SetInputConnection(st.GetOutputPort())
    fill.SetInsideValue(1)
    fill.SetOutsideValue(0)
    fill.SetOutputScalarTypeToUnsignedChar()
    fill.Update()
    return vtk_to_numpy(fill.GetOutput().GetPointData().GetScalars()).reshape(len(Z),len(Y),len(X)).view(bool)


def merge(*ids):
    field=np.zeros((len(Z),len(Y),len(X)),bool)
    for part in json.loads((ROOT/'print/onderdelen.json').read_text()):
        if int(part['name'][:2]) in ids:
            field |= scan(part)
    return field

def car_field():
    body=merge(2,3)
    glass=merge(7)
    # Versterk de ruitlijst en de voorruit aan de binnenzijde.
    upper=np.s_[222:,:,530:735]
    body[upper]=ndi.maximum_filter(body[upper],size=(7,5,7))
    panes=glass[upper]
    glass[upper]=ndi.maximum_filter(panes,size=(9,7,9),origin=(-1,0,-1))
    body |= glass
    del glass
    trim=merge(12)
    area=np.s_[214:260,:,610:720]
    body[area] |= ndi.maximum_filter(trim[area],size=(8,4,4),origin=(-3,0,0))
    del trim
    x,y=X[None,:],abs(Y[:,None])
    # Laat het interieur open tussen de Targabeugel en het dashboard.
    rear=x < -13.1-0.18*(y/14)**2
    cabin=(~rear)&(x<13.7-0.014*y*y)&(y<14.1)
    arches=(abs(x)-113.4*SCALE)**2
    roof=np.zeros_like(body[0])
    for i in reversed(range(len(Z))):
        z=Z[i]
        if z>21.5:
            roof |= body[i] & rear & (y<15.9)
            body[i] |= roof
            continue
        roof |= body[i] & (y<18.1)
        if z<14:
            roof |= cabin
        # Vrije rand tussen spatbord en band.
        void=(arches+max(z-7.92,0)**2<8.88**2)&(y>17.15)
        low=max(0,7.8-z)
        limit=np.maximum(16.4,17.6-low*.38)
        outline=(y<limit)&(abs(x+1.85)<48.9-low)
        if 4.8<z<20.6:
            # Houd de ronding van de flanken aan.
            edge=body[i] & (y<19.7)
            inside=np.maximum.accumulate(edge[:,::-1],axis=1) & np.maximum.accumulate(edge,axis=1)
            body[i] |= inside & roof & ~void & (y<19.4) & (abs(x+1.85)<46.5)
        if z>4.8:
            body[i] |= roof & outline & ~void
        else:
            body[i] &= False
    # Schuin aflopende rug onder de auto.
    for i in reversed(range(1,93)):
        z=Z[i]
        if z<=-.5:break
        cap=(y<min(16.5,10.6+z))&(abs(x+1.85)<40.7+z)
        body[i] |= cap & (np.maximum(abs(x+1.85)-36-z,0)**2+np.maximum(y-5.9-z,0)**2<22)
        body[i] |= ndi.minimum_filter(body[i+1],3)
    interior=merge(4,5)
    section=np.s_[148:280,74:367,402:690]
    interior[section]=ndi.maximum_filter(interior[section],size=(5,5,5))
    under=np.zeros_like(roof)
    for i in reversed(range(149,280)):
        under |= interior[i] & cabin
        body[i] |= under
    del interior
    wheel=merge(9)
    # Vul het asgat achter het wiel, laat het spaakreliëf aan de buitenkant vrij.
    for i,z in enumerate(Z):
        if z<16.2:
            disc=arches+(z-32.2*SCALE)**2
            body[i] |= (disc<7.7**2)&(y<16.85)&(y>12)
            body[i] |= (disc<5.05**2)&(y<18.2)&(y>15)
            body[i] |= wheel[i] | wheel[i,::-1]
    del wheel
    # Verbind de bovenrand zonder een vrijhangende lip boven de voorstoelen.
    for i in range(326,219,-1):
        region=body[i,85:356,512:702]
        front=region.argmax(axis=1)
        previous=body[i+1,85:356,512:702]
        start=previous.argmax(axis=1)+1+(i%4==0)
        px=np.arange(region.shape[1])
        region |= (px>=start[:,None]) & (px<front[:,None]) & previous.any(axis=1)[:,None]
    # Laat de wielkast op de binnenzijde van de band beginnen.
    for i in range(184,115,-1):
        body[i] |= ndi.minimum_filter(body[i+1],3) & (arches<9.3**2) & (y<18.6)

    # Schuine kanten onder uitkragende delen, binnen de band en onder de spiegel.
    for i in range(239,10,-1):
        above=body[i+1]
        z=Z[i]
        support=ndi.minimum_filter(above,3)
        if z<8:
            support |= ndi.minimum_filter(above,size=(3,1)) & (abs(x+1.85)<39) & (arches>9**2)
            support |= ndi.minimum_filter(above,size=(1,3)) & (y<12)
        body[i] |= support
        if z<8 or 14.5<z<21.8:
            toward=(np.roll(above,-1,axis=0)&(Y[:,None]>0))|(np.roll(above,1,axis=0)&(Y[:,None]<0))
            body[i] |= toward & (y>11) & (abs(x+1.85)<43) & ((arches>9**2)|(z>14.5))
        if z<5:
            # Laat de ronding van de banden doorlopen tot aan de voet.
            body[i] &= (y<=12.6+z) | (arches+(z-7.92)**2<8.06**2) | (arches>9**2)
        if z<4:
            body[i] |= (arches+(z-7.92)**2<7.9**2) & (y<16.75)
    # Extra schuine aansluiting tussen de afgeronde bumperhoeken en de voet.
    for i in range(110,10,-1):
        above=body[i+1]
        inward=(np.roll(above,-1,axis=0)&(Y[:,None]>0))|(np.roll(above,1,axis=0)&(Y[:,None]<0))
        body[i] |= inward & (y>10) & (abs(x+1.85)<45) & (arches>9.15**2) & (Z[i]>3.6)
        body[i] |= ndi.minimum_filter(above,3)
    # Dicht de montagespleten van de verkleinde panelen.
    body=ndi.minimum_filter(ndi.maximum_filter(body,size=5),size=5)
    return body

def surface(a):
    from vtkmodules.vtkCommonDataModel import vtkImageData
    from vtkmodules.vtkFiltersCore import vtkFlyingEdges3D, vtkDecimatePro
    raw=ndi.gaussian_filter(a.view(np.uint8)*255,1.75)
    img=vtkImageData()
    img.SetDimensions(*raw.shape[::-1])
    img.SetSpacing(*([PITCH]*3))
    img.SetOrigin(X[0],Y[0],Z[0])
    img.GetPointData().SetScalars(numpy_to_vtk(raw.ravel(),deep=False))
    mc=vtkFlyingEdges3D()
    mc.SetInputData(img)
    mc.ComputeNormalsOff()
    mc.SetValue(0,123.47)
    mc.Update()
    print('vlak',mc.GetOutput().GetNumberOfCells(),flush=True)
    dec=vtkDecimatePro()
    dec.SetInputConnection(mc.GetOutputPort())
    dec.PreserveTopologyOn()
    dec.SetTargetReduction(.91)
    dec.Update()
    p=dec.GetOutput()
    # Behoud alleen de buitenkant, zonder de kleine holtes van de oude asgaten.
    from vtkmodules.vtkFiltersCore import vtkPolyDataConnectivityFilter
    conn=vtkPolyDataConnectivityFilter()
    conn.SetInputData(p)
    conn.SetExtractionModeToLargestRegion()
    conn.Update()
    p=conn.GetOutput()
    v=vtk_to_numpy(p.GetPoints().GetData())
    f=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
    return mf.Manifold(mf.Mesh(v,np.array(f,np.uint32))).simplify(.024)


M=mf.Manifold
C=mf.CrossSection
NAME='porsche-911-targa-op-sokkel-v1'
TOP=3.6

def base():
    # Ondiepe voet met afgeronde hoeken en een schuine rand rondom.
    def tier(inset,z,h):
        outline=C.square((102,46),True).offset(5-inset,quality=64)
        return outline.extrude(h).translate((0,4,z))
    bottom=tier(.45,0,.1)
    belt=tier(0,.55,2.25)
    top=tier(.8,TOP-.08,.08)
    plate=M.batch_hull([bottom,belt,top])
    label=TextPath((0,0),'911 Targa',size=7.6,prop=FontProperties(family='DejaVu Sans',weight='bold',style='oblique'))
    letters=C.even_odd(label.to_polygons())
    x0,y0,x1,y1=letters.bounds()
    letters=letters.translate((-(x0+x1)/2,-(y0+y1)/2))
    text=letters.extrude(.87).rotate((0,0,180)).translate((0,25.6,TOP-.15))
    # Twee verzonken lijnen aan weerszijden van het opschrift.
    for sign in (-1,1):
        groove=C.square((25,.12),True).offset(.34).extrude(.8)
        plate-=groove.translate((sign*34,25.6,TOP-.48))
    return plate+text

def details(car):
    # Diepere naden en afgeronde lampranden blijven op een kleine schaal zichtbaar.
    for sign in (-1,1):
        for x in (-113.4*SCALE,113.4*SCALE):
            y=19.25 if x<0 else 18.98
            def side(profile,depth,start):
                return profile.extrude(depth).rotate((-90*sign,0,0)).translate((x,sign*start,32.2*SCALE))
            # De vijf spaakbladen in reliëf met een doorlopend velgbed.
            car-=side(C.circle(4.75,80),4,18.05)
            rim=C.circle(4.84,80)-C.circle(4.13,80)
            car+=side(rim,y-17.85,17.85)
            petal=C([[0,-.55],[2.65,-.88],[4.19,-.55],[4.19,.55],[2.65,.88],[0,.55]])
            star=C.circle(1.47,48)
            for i in range(5):
                star+=petal.rotate(-sign*(90+72*i))
            car+=side(star,y-18.11,17.86)
            car+=side(C.circle(1,48),y-17.6,17.85)
        # Ronde koplampen in de toppen van de spatborden.
        def lamp(profile,depth):
            return profile.extrude(depth).rotate((0,66,0)).translate((41.3,15.2*sign,15.85))
        car+=lamp(C.circle(2.78,72),2.05)
        car+=lamp(C.circle(2.78,72)-C.circle(2.15,72),2.47)
        # Deurnaad langs beide stijlen en de onderrand.
        for x in (-12.8,12.9):
            car-=M.cube((.72,3,13.3),True).translate((x,sign*19.56,14.22))
        car-=M.cube((26.42,3,.65),True).translate((.05,sign*19.22,7.85))
    # Koelsleuven boven de motor, langs de helling van de motorklep.
    for x in [-43.9,-42.6,-41.3,-40,-38.7,-37.4]:
        z=22.36+.49*(x+40)
        car-=M.cube((.72,20,2.1),True).rotate((0,-26,0)).translate((x,0,z+.41))
    return car

def assemble(m):
    m=details(m)
    lo,_,_,hi,_,_=m.bounding_box()
    car=m.translate((-(hi+lo)/2,0,0)).scale(100/(hi-lo)).translate((0,0,TOP-.39))
    print('auto',car.bounding_box())
    model=(car+base()).as_original().simplify(.001)
    print('sokkel',model.status(),model.num_tri(),model.bounding_box(),model.genus(),model.volume())
    assert model.status()==mf.Error.NoError and model.genus()==0

    folder = PROJECT / 'print'
    for ext in ('stl', '3mf'):
        (folder / ext).mkdir(parents=True, exist_ok=True)
    export_print(folder, NAME, model)
    verify(folder)
    viewer_mesh(model)


def viewer_mesh(model):
    """Licht kijkmodel voor de projectpagina en de kaart, ook bij lokaal openen."""
    mesh = model.simplify(.075).to_mesh()
    # Coördinaten in honderdsten van een mm, gelezen als cm in de browser.
    vertices = np.rint(mesh.vert_properties[:, :3] * 100).astype('<i2')
    assert len(vertices) < 65536
    buffer = vertices.tobytes() + mesh.tri_verts.astype('<u2').tobytes()
    data = b64encode(buffer).decode('ascii')
    (PROJECT / (NAME + '.js')).write_text(
        '// Kijkmodel uit de CAD-bron. Gebruik de STL of 3MF om te printen.\n'
        f'const targaMesh = {{ count: {len(vertices)}, data: "{data}" }};\n'
    )


def verify(folder):
    """Controleer na het schrijven ook de eenheden en de driehoeken van beide bestanden."""
    s = trimesh.load_mesh(folder / 'stl' / (NAME + '.stl'))
    assert s.is_volume and s.body_count == 1 and s.euler_number == 2
    assert min(s.area_faces) > 0 and s.bounds[0, 2] == 0
    assert np.allclose(s.extents[:2], [112, 56]) and max(s.extents) < 256
    assert np.isclose(np.ptp(s.vertices[s.vertices[:, 2] > TOP + 1, 0]), 100)
    with ZipFile(folder / '3mf' / (NAME + '.3mf')) as archive:
        root = ElementTree.fromstring(archive.read('3D/3dmodel.model'))
    assert root.get('unit') == 'millimeter'
    assert len(root.findall('.//{*}item')) == len(root.findall('.//{*}object')) == 1
    vertices = np.array([[v.get(a) for a in 'xyz']
                         for v in root.iterfind('.//{*}vertex')], dtype=np.float32)
    faces = np.array([[f.get(a) for a in ('v1', 'v2', 'v3')]
                      for f in root.iterfind('.//{*}triangle')], dtype=np.int32)
    assert np.array_equal(vertices[faces], s.triangles)
    print(f'{len(faces)} driehoeken, één gesloten volume. STL en 3MF komen overeen.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--controle']:
        verify(PROJECT / 'print')
    else:
        # Gebruik dezelfde precisie als de STL-bron voor de bewerkingen in reliëf.
        mesh = surface(car_field()).to_mesh()
        raw = trimesh.Trimesh(mesh.vert_properties, mesh.tri_verts, process=False)
        s = trimesh.load_mesh(BytesIO(raw.export(file_type='stl')), file_type='stl')
        assemble(M(mf.Mesh64(np.array(s.vertices), np.array(s.faces, np.uint64))))
