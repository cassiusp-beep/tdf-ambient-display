# Wave Box render setup for Rhino 8 (IronPython via the rhinomcp socket): warm paper backdrop #F4F1EA,
# shadow-only ground, soft key and fill area lights, named views. Placeholders: __VIEW__, __CAPTURE__ (png path or '').
import math, Rhino, System, scriptcontext as sc
from Rhino.Geometry import Point3d, Vector3d, Plane
from System.Drawing import Color, Size
doc = sc.doc
PAPER = Color.FromArgb(244, 241, 234)
rs = doc.RenderSettings
rs.BackgroundStyle = Rhino.Display.BackgroundStyle.SolidColor
rs.BackgroundColorTop = PAPER
rs.AmbientLight = Color.FromArgb(0, 0, 0)
rs.ImageSize = Size(2400, 1600)
rs.UseViewportSize = False
doc.RenderSettings = rs
gp = doc.GroundPlane
gp.Enabled = True; gp.ShadowOnly = True; gp.Altitude = 0.0
sky = doc.Lights.Skylight
sky.Enabled = True; sky.ShadowIntensity = 0.9
sun = doc.Lights.Sun
sun.Enabled = False
# area lights (rectangular): key from the front left and high, fill from the right, rim from behind
for o in list(doc.Lights):
    if o.Name and o.Name.startswith('WB_'): doc.Lights.Delete(o.Index, True)
def rect(name, centre, aim, w, h, intensity):
    d = Vector3d(aim - centre); d.Unitize()
    up = Vector3d.ZAxis if abs(d.Z) < 0.95 else Vector3d.XAxis
    x = Vector3d.CrossProduct(d, up); x.Unitize(); y = Vector3d.CrossProduct(x, d); y.Unitize()
    L = Rhino.Geometry.Light()
    L.LightStyle = Rhino.Geometry.LightStyle.WorldRectangular
    L.Location = centre - x * (w / 2) - y * (h / 2)
    L.Length = x * w; L.Width = y * h
    L.Direction = d
    L.Intensity = intensity; L.Diffuse = Color.FromArgb(255, 250, 242)
    L.Name = name
    doc.Lights.Add(L)
C = Point3d(0, 0, 150)
rect('WB_key', Point3d(-700, 500, 1100), C, 700, 700, 0.3)
rect('WB_fill', Point3d(800, 700, 500), C, 900, 600, 0.08)
rect('WB_rim', Point3d(300, -900, 700), C, 600, 400, 0.12)
VIEWS = {   # name: (camera, target, lens mm)
    'Hero_3Q':   (Point3d(-690, 640, 520), Point3d(0, 0, 128), 55),
    'Low_Wave':  (Point3d(-430, 400, 330), Point3d(10, -10, 205), 45),
    'Top_Grid':  (Point3d(-140, 120, 1150), Point3d(0, 0, 230), 75),
    'Front_N':   (Point3d(0, 980, 330), Point3d(0, 0, 128), 55),
    'Eye_Level':     (Point3d(-900, 420, 260), Point3d(0, 0, 150), 60),
    'Detail_Corner': (Point3d(-310, 330, 380), Point3d(-105, 105, 236), 60),
    'Detail_Pins':   (Point3d(-260, 230, 330), Point3d(-40, 30, 245), 60),
    'High_3Q_W':     (Point3d(-760, -560, 640), Point3d(0, 0, 135), 60),
    'Wave_Close':    (Point3d(-330, 300, 420), Point3d(0, 0, 238), 50),
}
view = doc.Views.ActiveView
if view is None: view = doc.Views.GetViewList(True, False)[0]
vp = view.ActiveViewport
vp.ChangeToPerspectiveProjection(True, 50)
for nm, (cam, tgt, lens) in VIEWS.items():
    vp.SetCameraLocations(tgt, cam); vp.Camera35mmLensLength = lens
    i = doc.NamedViews.FindByName(nm)
    if i >= 0: doc.NamedViews.Delete(i)
    doc.NamedViews.Add(nm, vp.Id)
cam, tgt, lens = VIEWS['__VIEW__']
vp.SetCameraLocations(tgt, cam); vp.Camera35mmLensLength = lens
mode = Rhino.Display.DisplayModeDescription.FindByName('Raytraced')
vp.DisplayMode = mode
vp.ConstructionGridVisible = False; vp.ConstructionAxesVisible = False; vp.WorldAxesVisible = False
view.Redraw()
cap = r'__CAPTURE__'
if cap:
    bmp = view.CaptureToBitmap(Size(1500, 1000))
    bmp.Save(cap)
print('ok', '__VIEW__', cap)
