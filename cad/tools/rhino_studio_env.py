# Studio HDRI (cad/rhino/tex/dl/studio.hdr, Poly Haven CC0) for skylight and reflections; background stays solid white. Dec 13.
import Rhino, System, scriptcontext as sc
doc = sc.doc
HDR = r'/Users/cassiuspalacio/Documents/UC Berkeley TDF/PhysComp/Ambient Display/tdf-ambient-display/cad/rhino/tex/dl/studio.hdr'
U = Rhino.Render.RenderSettings.EnvironmentUsage
for e in list(doc.RenderEnvironments):
    if e.Name == 'WB_studio_hdri': doc.RenderEnvironments.Remove(e)
se = Rhino.Render.SimulatedEnvironment()
se.BackgroundColor = System.Drawing.Color.White
st = Rhino.Render.SimulatedTexture(doc); st.Filename = HDR
se.BackgroundImage = st
P = Rhino.Render.SimulatedEnvironment.BackgroundProjections
print([n for n in System.Enum.GetNames(P)])
se.BackgroundProjection = getattr(P, 'Equirectangular', None) or getattr(P, 'Spherical')
env = Rhino.Render.RenderEnvironment.NewBasicEnvironment(se, doc)
env.Name = 'WB_studio_hdri'; ok = True
doc.RenderEnvironments.Add(env)
env = [e for e in doc.RenderEnvironments if e.Name == 'WB_studio_hdri'][0]
rs = doc.RenderSettings
for u in (U.Skylighting, U.Reflection):
    rs.SetRenderEnvironmentOverride(u, True); rs.SetRenderEnvironmentId(u, env.Id)
doc.RenderSettings = rs
sky = doc.Lights.Skylight; sky.Enabled = True
print('child ok', ok, 'proj', env.GetParameter('background-projection'), 'sky', doc.Lights.Skylight.Enabled,
      'bg', doc.RenderSettings.BackgroundStyle)
