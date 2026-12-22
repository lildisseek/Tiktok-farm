"""черновик через Workbench: стекло и блики прячем (Workbench рисует их сплошными)"""
import bpy,sys
a=sys.argv[sys.argv.index("--")+1:];s=bpy.context.scene;s.render.engine='BLENDER_WORKBENCH';s.render.use_motion_blur=False;h=s.display.shading;h.light='STUDIO';h.color_type='VERTEX';h.show_shadows=False;h.show_cavity=True;h.cavity_type='SCREEN';s.display.render_aa='5';h.background_type='VIEWPORT';h.background_color=(.35,.55,.80)
for o in list(bpy.data.objects):
    if o.name.startswith(("Стекло","Блики","Ободки","Рваный","Луч")):bpy.data.objects.remove(o)
s.render.resolution_x,s.render.resolution_y=int(a[1]),int(a[1])*16//9;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=88;s.frame_start,s.frame_end=int(a[2]),int(a[3]);s.render.filepath=a[0]+"/#####.jpg";bpy.ops.render.render(animation=True)
