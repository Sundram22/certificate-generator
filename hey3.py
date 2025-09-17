import streamlit as st
from PIL import Image, ImageDraw
from io import BytesIO
import requests
from my_fonts import load_font, fonts_dict

# -----------------------------
# Streamlit Page Config
# -----------------------------
st.set_page_config(page_title="Certificate Generator", layout="centered")
st.title("🎓 Personalized Certificate Generator (Offline Fonts)")

st.markdown("Fill in your details below to generate your certificate.")

# -----------------------------
# Step 1: Student Input
# -----------------------------
name = st.text_input("Enter Your Name")
year = st.text_input("Enter Your Year")
semester = st.text_input("Enter Semester")

# -----------------------------
# Step 2: Load Certificate Template from Google Drive
# -----------------------------
image_url = "https://drive.google.com/uc?export=download&id=13VqwrdVbwzlA7SPuLTIJtPPU2JE9E1qI"
try:
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(image_url, headers=headers, stream=True, timeout=10)
    response.raise_for_status()
    template = Image.open(BytesIO(response.content)).convert("RGB")
except Exception as e:
    st.error(f"❌ Failed to load certificate template! Error: {e}")
    st.stop()

# -----------------------------
# Step 3: Default Text Positions
# -----------------------------
name_pos = (650, 409)
year_pos = (1028, 411)
semester_pos = (163, 460)

# -----------------------------
# Step 4: Font Selection and Size
# -----------------------------
st.subheader("🖊 Select Fonts and Sizes")

font_options = list(fonts_dict.keys())

font_name_selected = st.selectbox("Font for Name", font_options)
font_year_selected = st.selectbox("Font for Year", font_options)
font_semester_selected = st.selectbox("Font for Semester", font_options)

name_size = st.slider("Name Font Size", 20, 150, 38)
year_size = st.slider("Year Font Size", 15, 100, 38)
semester_size = st.slider("Semester Font Size", 15, 100, 38)

# -----------------------------
# Step 5: Generate Certificate
# -----------------------------
if st.button("Generate Certificate"):
    if not name.strip() or not year.strip() or not semester.strip():
        st.warning("⚠️ Please fill all fields to generate certificate.")
    else:
        cert = template.copy()
        draw = ImageDraw.Draw(cert)

        # Load fonts from my_fonts.py (base64)
        font_name = load_font(font_name=font_name_selected, size=name_size)
        font_year = load_font(font_name=font_year_selected, size=year_size)
        font_semester = load_font(font_name=font_semester_selected, size=semester_size)

        # Draw centered text function
        def draw_centered_text(draw_obj, text, pos, font, fill=(0,0,0)):
            bbox = draw_obj.textbbox((0,0), text, font=font)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            x, y = pos
            draw_obj.text((x - w/2, y - h/2), text, font=font, fill=fill)

        # Draw text
        draw_centered_text(draw, name, name_pos, font_name)
        draw_centered_text(draw, year, year_pos, font_year)
        draw_centered_text(draw, semester, semester_pos, font_semester)

        # Show preview
        st.image(cert, caption="🖼 Generated Certificate Preview", use_container_width=True)

        # Save as PDF
        pdf_buffer = BytesIO()
        cert.save(pdf_buffer, format="PDF")
        pdf_buffer.seek(0)

        st.success("🎉 Your certificate is ready!")
        st.download_button(
            label="📥 Download Certificate PDF",
            data=pdf_buffer,
            file_name=f"certificate_{name.replace(' ', '_')}.pdf",
            mime="application/pdf"
        )

# -----------------------------
# Permanent Footer
# -----------------------------
st.markdown("""
<div style="position: fixed; bottom: 0; left: 0; right: 0; 
            background-color: #f8f9fa; padding: 10px; 
            text-align: center; font-size: 16px; 
            font-family: Arial; color: #0b5394; 
            border-top: 1px solid #ddd;">
    ✅ Made by <b>Asst. Prof. Sundram Tiwari</b>
</div>
""", unsafe_allow_html=True)
