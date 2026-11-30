# Exercise lazy Sdr MaterialX discovery after installation into the test prefix.
# Importing pxr.UsdMtlx alone does not reproduce the crash in issue #40.
from pxr import Sdr

node = Sdr.Registry().GetShaderNodeByIdentifier("ND_open_pbr_surface_surfaceshader")
assert node, "OpenPBR Surface shader definition was not discovered"
assert "base_color" in node.GetShaderInputNames()
