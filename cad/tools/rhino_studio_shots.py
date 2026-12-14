# Wave Box studio shots in the Turntable Dragon style (Rhino 8, IronPython via the rhinomcp socket).
# White seamless backdrop, shadow-only ground, large soft key upper left + fill + rim, Filmic tone mapping,
# 85 mm lens with manual focal blur, square Rhino Render (Cycles) output saved with SaveRenderWindowAs.
# Placeholders: __SHOT__ (key in SHOTS), __OUT__ (png path), __SIZE__ (px), __SAMPLES__, __TRANSP__ (0/1).
import math, os, time, System, Rhino, scriptcontext as sc, rhinoscriptsyntax as rs
from Rhino.Geometry import Point3d as P, Vector3d as V
from System.Drawing import Color, Size
doc = Rhino.RhinoDoc.ActiveDoc; sc.doc = doc

# ---- environment ----
rset = doc.RenderSettings
rset.BackgroundStyle = Rhino.Display.BackgroundStyle.SolidColor
rset.BackgroundColorTop = Color.White; rset.BackgroundColorBottom = Color.White
rset.AmbientLight = Color.Black
rset.UseViewportSize = False
rset.ImageSize = Size(__SIZE__, __SIZE__)
rset.TransparentBackground = bool(__TRANSP__)
doc.RenderSettings = rset
gp = doc.GroundPlane; gp.Enabled = True; gp.ShadowOnly = True; gp.Altitude = 0.0
doc.Lights.Skylight.Enabled = __SKY__
doc.Lights.Sun.Enabled = False
U = Rhino.Render.PostEffects.PostEffectUuids; PT = Rhino.Render.PostEffects.PostEffectType
rset = doc.RenderSettings
try:
    rset.PostEffects.SetSelectedPostEffect(PT.ToneMapping, U.ToneMapper_Filmic)
    f = rset.PostEffects.PostEffectDataFromId(U.ToneMapper_Filmic); f.On = True; f.Shown = True
except Exception as e:
    print('filmic err', e)
doc.RenderSettings = rset

# ---- lights (dragon rig scaled x2.2 for a 250 mm box; front of the box is +Y) ----
for i in range(doc.Lights.Count - 1, -1, -1):
    doc.Lights.Delete(i, True)
TGT = P(0, 0, 140)
def rect_light(name, c, w, h, k, col=(255, 252, 246)):
    d = TGT - c; d.Unitize()
    x = V.CrossProduct(d, V.ZAxis); x.Unitize(); y = V.CrossProduct(x, d); y.Unitize()
    L = Rhino.Geometry.Light(); L.LightStyle = Rhino.Geometry.LightStyle.WorldRectangular
    L.Length = x * w; L.Width = y * h; L.Location = c - x * (w / 2.0) - y * (h / 2.0)
    L.Direction = d; L.Intensity = k; L.Name = name; L.Diffuse = Color.FromArgb(*col)
    doc.Lights.Add(L)
rect_light('Key', P(-1150, 840, 1250), 1300, 1300, __KEY__)
rect_light('Fill', P(1150, 1000, 400), 1100, 900, __FILL__, (246, 249, 255))
rect_light('Rim', P(570, -1150, 920), 660, 440, __RIM__)

# ---- Cycles samples ----
asm = [a for a in System.AppDomain.CurrentDomain.GetAssemblies() if a.GetName().Name == 'RhinoCyclesCore'][0]
st = System.Activator.CreateInstance(asm.GetType('RhinoCyclesCore.Settings.EngineDocumentSettings'), System.UInt32(doc.RuntimeSerialNumber))
st.UseDocumentSamples = True; st.Samples = __SAMPLES__
# bump strength lives in the texture images (render_textures.py); the Cycles bump factor is read-only here

# ---- shots: (camera, target, lens, f-stop, focus point, up) ----
def orbit(tgt, az_deg, el_deg, dist):   # az 0 = camera on +Y (front), positive az swings to -X (left)
    a, e = math.radians(az_deg), math.radians(el_deg)
    return P(tgt.X - dist * math.cos(e) * math.sin(a), tgt.Y + dist * math.cos(e) * math.cos(a), tgt.Z + dist * math.sin(e))
FRONT_PIN = P(-75, 75, 250)
FRONT_EDGE = P(-110, 110, 200)
SHOTS = {   # Dec 13 review: the posts are the subject, so focus on them; f/0 = no focal blur
    'hero':      (orbit(P(0, 0, 150), 42, 30, 1650), P(0, 0, 150), 85, 22.0, FRONT_PIN, V.ZAxis),
    'side':      (orbit(P(0, 0, 140), 35, 14, 1850), P(0, 0, 140), 85, 11.0, FRONT_PIN, V.ZAxis),
    'closeup':   (orbit(P(-40, 40, 245), 45, 24, 520), P(-40, 40, 245), 85, 22.0, FRONT_PIN, V.ZAxis),
    'top':       (orbit(P(0, 0, 215), -40, 50, 1450), P(0, 0, 215), 85, 11.0, P(75, -75, 250), V.ZAxis),
    'elevation': (P(1840, 1840, 215), P(0, 0, 215), 200, 0, P(0, 0, 245), V.ZAxis),   # along the wave fronts (x - y const): pins in step line up
}
cam, tgt, lens, fstop, focus, up = SHOTS['__SHOT__']
v = doc.Views.ActiveView; vp = v.ActiveViewport
if not vp.IsPerspectiveProjection: vp.ChangeToPerspectiveProjection(True, lens)
vp.SetCameraLocations(tgt, cam); vp.Camera35mmLensLength = lens; vp.CameraUp = up
nm = 'S_' + '__SHOT__'
i = doc.NamedViews.FindByName(nm)
if i >= 0: doc.NamedViews.Delete(i)
idx = doc.NamedViews.Add(nm, v.ActiveViewportID)
vi = doc.NamedViews[idx]
vi.FocalBlurMode = Rhino.DocObjects.ViewInfoFocalBlurModes.Manual if fstop else getattr(Rhino.DocObjects.ViewInfoFocalBlurModes, 'None')
vi.FocalBlurDistance = cam.DistanceTo(focus); vi.FocalBlurAperture = fstop or 64
vi.FocalBlurJitter = 0.1; vi.FocalBlurSampleCount = 10
doc.NamedViews.Delete(idx); idx = doc.NamedViews.Add(vi)
doc.NamedViews.Restore(idx, v, False)
vp.ConstructionGridVisible = False; vp.ConstructionAxesVisible = False; vp.WorldAxesVisible = False
vp.DisplayMode = Rhino.Display.DisplayModeDescription.FindByName('Shaded')
doc.Views.Redraw()

out = r'__OUT__'
if os.path.exists(out): os.remove(out)
t = time.time()
rs.Command('_-Render', False)
t1 = time.time()
while time.time() - t1 < __SETTLE__:      # let denoise, Filmic and DOF post effects finish
    Rhino.RhinoApp.Wait(); time.sleep(0.2)
rs.Command('_-SaveRenderWindowAs "%s"' % out, False)
rs.Command('_-CloseRenderWindow', False)
print('shot', '__SHOT__', os.path.exists(out), round(time.time() - t, 1), 's')
