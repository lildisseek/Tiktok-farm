import bpy,sys
a=sys.argv[sys.argv.index("--")+1:];s=bpy.context.scene;s.render.resolution_x,s.render.resolution_y=int(a[1]),int(a[1])*16//9;s.eevee.taa_render_samples=int(a[2]);s.render.image_settings.file_format='JPEG'
for f in a[3].split(","):s.frame_set(int(f));s.render.filepath=f"{a[0]}/{int(f):05d}.jpg";bpy.ops.render.render(write_still=True)
