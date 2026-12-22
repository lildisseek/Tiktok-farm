import bpy,sys
a=sys.argv[sys.argv.index("--")+1:];s=bpy.context.scene;s.render.engine='BLENDER_EEVEE_NEXT';s.render.use_motion_blur=False;s.eevee.taa_render_samples=int(a[2]);s.eevee.shadow_resolution_scale=.35
s.render.resolution_x,s.render.resolution_y=int(a[1]),int(a[1])*16//9;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=90
for f in map(int,a[3].split(",")):s.frame_set(f);s.render.filepath=f"{a[0]}/{f:05d}.jpg";bpy.ops.render.render(write_still=True)
