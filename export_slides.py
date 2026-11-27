import os
import win32com.client

ppt_path = os.path.abspath("JalDrishti_Comprehensive_Master_Presentation.pptx")
out_dir = os.path.abspath("slide_images")
os.makedirs(out_dir, exist_ok=True)

ppt_app = win32com.client.Dispatch("PowerPoint.Application")
presentation = ppt_app.Presentations.Open(ppt_path, WithWindow=False)

for i, slide in enumerate(presentation.Slides):
    slide_file = os.path.join(out_dir, f"slide_{i+1:02d}.png")
    slide.Export(slide_file, "PNG", 1920, 1080)
    print(f"Exported slide {i+1} to {slide_file}")

presentation.Close()
ppt_app.Quit()
print("All slides exported successfully!")
