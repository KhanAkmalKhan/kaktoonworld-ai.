
import streamlit as st

st.set_page_config(
    page_title="KAKtoonworld AI Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 KAKtoonworld AI Cartoon Studio")
st.subheader("Create 3D Cartoon Stories, Images & Video Prompts")

st.info("Your free AI cartoon production assistant")

story = st.text_area(
    "Enter your cartoon story or idea:",
    placeholder="Example: Aman finds a magical watch in a forest..."
)

character = st.text_area(
    "Describe your main character:",
    value="A cute 10-year-old Indian cartoon boy, big expressive brown eyes, black hair, blue shirt, red shoes."
)

style = st.selectbox(
    "Choose animation style:",
    ["3D Pixar-inspired cartoon",
     "Ultra realistic 3D animation",
     "Disney-inspired fantasy cartoon",
     "Realistic cinematic animation"]
)

language = st.selectbox(
    "Story language:",
    ["Hindi", "English", "Roman Hindi"]
)

duration = st.select_slider(
    "Video duration:",
    options=["30 seconds", "1 minute", "2 minutes",
             "3 minutes", "5 minutes", "10 minutes"]
)

scene_count = st.slider(
    "Number of scenes:",
    min_value=3,
    max_value=20,
    value=8
)

if st.button("✨ Generate My Cartoon Production Pack"):
    if not story.strip():
        st.warning("Please enter a story idea first.")
    else:
        st.markdown("## 🎭 Character Consistency Guide")
        st.write(character)
        st.write(
            "Keep exactly the same face, eyes, hairstyle, "
            "clothing, body proportions and colors in every scene. "
            "Do not redesign the character."
        )

        st.markdown("## 📖 Story & Scene Production")

        output = f"KAKtoonworld AI Production Pack\n\n"
        output += f"Story: {story}\n"
        output += f"Style: {style}\n\n"

        for i in range(1, scene_count + 1):
            scene = f"""
SCENE {i}

STORY:
{story}

IMAGE GENERATION PROMPT:
Create a professional {style} scene.
Main character: {character}
Scene number: {i} of {scene_count}.
Use cinematic lighting, detailed textures,
expressive faces, beautiful backgrounds,
high-quality 3D rendering and 16:9 composition.
Maintain exact character consistency.

NEGATIVE PROMPT:
Different face, different hairstyle, different clothes,
extra fingers, distorted body, blurry image,
low quality, inconsistent character design.

IMAGE TO VIDEO PROMPT:
Animate this scene with natural body movement,
realistic facial expressions, smooth camera movement,
natural blinking, cinematic lighting and fluid animation.
Preserve the original character identity and clothing.
Do not change the face or character design.

VOICEOVER:
Write the narration and dialogue for scene {i}
in {language}.
"""
            st.markdown(f"### 🎬 Scene {i}")
            st.text_area(
                f"Scene {i} production prompts",
                value=scene,
                height=270,
                key=f"scene_{i}"
            )
            output += scene + "\n\n"

        st.success("Your production pack is ready!")

        st.download_button(
            "⬇️ Download Complete Production Pack",
            data=output,
            file_name="KAKtoonworld_production.txt",
            mime="text/plain"
        )

st.divider()
st.caption("Made for KAKtoonworld | AI Cartoon Production Studio")
