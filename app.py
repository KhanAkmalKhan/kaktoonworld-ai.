import re
import streamlit as st

st.set_page_config(
    page_title="KAKtoonworld AI Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 KAKtoonworld AI Studio")
st.caption("Free cartoon story planner • Scene prompts • Character consistency • Production pack")

st.info(
    "This version works without a paid API. It organizes your supplied story into "
    "scene-specific production prompts. It does not itself render AI images or videos."
)

with st.sidebar:
    st.header("Video settings")
    language = st.selectbox("Language", ["Hindi", "Roman Hindi", "English"])
    style = st.selectbox(
        "Animation style",
        [
            "High-quality 3D kids cartoon",
            "Realistic cinematic 3D animation",
            "Colorful family-friendly 3D animation",
            "Stylized 3D comedy animation",
        ],
    )
    aspect_ratio = st.selectbox("Aspect ratio", ["16:9 YouTube", "9:16 Shorts/Reels", "1:1 Square"])
    duration = st.selectbox(
        "Target duration",
        ["30 seconds", "1 minute", "2 minutes", "3 minutes", "4 minutes", "5 minutes", "10 minutes"],
    )
    scene_count = st.slider("Number of scenes", 3, 20, 8)

st.subheader("1. Story and characters")
story = st.text_area(
    "Paste your complete story here",
    height=180,
    placeholder="Example: Motu is late for school. He reaches class and makes everyone laugh...",
)

character = st.text_area(
    "Main character description (keep this exact description for every scene)",
    value=(
        "Motu: a cute chubby 10-year-old Indian cartoon boy, round friendly face, "
        "large expressive brown eyes, short neat black hair, yellow T-shirt, "
        "blue shorts and red shoes. Same face, hairstyle, outfit, body proportions "
        "and colors in every scene."
    ),
    height=110,
)

supporting_characters = st.text_area(
    "Other characters (optional)",
    placeholder="Chintu: slim Indian cartoon boy, green shirt, navy shorts...",
    height=80,
)

visual_notes = st.text_input(
    "Location / visual setting (optional)",
    placeholder="Indian school classroom, playground and school corridor",
)

def split_story(text, count):
    """Split supplied story into scene-sized chunks without inventing plot events."""
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return []

    # Prefer paragraphs as scene boundaries when the user supplied them.
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if len(paragraphs) >= 2:
        units = paragraphs
    else:
        units = re.split(r"(?<=[.!?।])\s+", text)
        units = [u.strip() for u in units if u.strip()]

    if len(units) <= count:
        return units

    # Distribute adjacent sentences/paragraphs evenly across the requested scenes.
    groups = [[] for _ in range(count)]
    for index, unit in enumerate(units):
        groups[min(index * count // len(units), count - 1)].append(unit)
    return [" ".join(group) for group in groups if group]

camera_choices = [
    "wide establishing shot, then a gentle push-in",
    "medium two-shot showing the characters interacting",
    "close-up on facial expressions, then reveal the surroundings",
    "over-the-shoulder shot with clear character eyelines",
    "low-angle comedic shot with readable body language",
    "side-tracking shot following the character's movement",
    "reaction close-up followed by a wider group shot",
    "wide shot with a slow cinematic camera pan",
]

motion_choices = [
    "natural walking and hand gestures; subtle head movement and blinking",
    "clear facial reaction, natural lip movement and a small body movement",
    "smooth character movement with believable timing and weight",
    "a brief comedic pause, then a readable reaction from the other character",
    "gentle camera movement; keep the character's face visible",
    "natural interaction between characters; avoid sudden or exaggerated morphing",
]

if st.button("✨ Build my scene-by-scene production pack", type="primary", use_container_width=True):
    if not story.strip():
        st.error("Please paste a story first.")
    elif not character.strip():
        st.error("Please add a main character description.")
    else:
        scenes = split_story(story, scene_count)
        st.session_state["kak_scenes"] = scenes
        st.session_state["kak_story"] = story
        st.session_state["kak_character"] = character
        st.session_state["kak_supporting"] = supporting_characters
        st.session_state["kak_style"] = style
        st.session_state["kak_language"] = language
        st.session_state["kak_ratio"] = aspect_ratio
        st.session_state["kak_duration"] = duration
        st.session_state["kak_location"] = visual_notes

if "kak_scenes" in st.session_state:
    scenes = st.session_state["kak_scenes"]
    character = st.session_state["kak_character"]
    supporting = st.session_state["kak_supporting"]
    style = st.session_state["kak_style"]
    language = st.session_state["kak_language"]
    ratio = st.session_state["kak_ratio"]
    location = st.session_state["kak_location"]
    duration = st.session_state["kak_duration"]

    st.divider()
    st.header("2. Your production scenes")
    st.caption(
        f"{len(scenes)} scenes • {duration} target • {ratio} • {style}"
    )

    full_output = [
        "KAKtoonworld AI Studio — Production Pack",
        f"Target duration: {duration}",
        f"Format: {ratio}",
        f"Style: {style}",
        "",
        "MAIN CHARACTER CONSISTENCY:",
        character,
        "",
        "SUPPORTING CHARACTERS:",
        supporting or "Not specified",
        "",
    ]

    for idx, scene_text in enumerate(scenes):
        scene_no = idx + 1
        camera = camera_choices[idx % len(camera_choices)]
        motion = motion_choices[idx % len(motion_choices)]
        setting_line = f"Setting: {location}." if location else ""

        image_prompt = f"""
Create scene {scene_no} of a family-friendly {style}.
SCENE ACTION: {scene_text}
MAIN CHARACTER — preserve exactly: {character}
SUPPORTING CHARACTERS: {supporting or "Only include characters required by the scene action."}
{setting_line}
COMPOSITION: {camera}. Clear readable expressions and full scene context.
VISUAL QUALITY: detailed 3D materials, appealing character design, natural shadows,
cinematic lighting, clean composition, polished animation-film quality.
FORMAT: {ratio}. Keep important characters and action inside the frame.
CONTINUITY: same face, eyes, hairstyle, clothing, body proportions and colors
as the character reference. Do not redesign the character.
""".strip()

        video_prompt = f"""
Animate this exact scene: {scene_text}
Character identity: preserve the exact reference appearance: {character}
Movement: {motion}
Camera: {camera}
Keep body motion physically coherent, expressions readable and timing suitable
for a children's comedy. Preserve the scene background, clothing and character
identity throughout. No face morphing, costume changes, flicker or sudden scene cuts.
""".strip()

        negative_prompt = (
            "different face, changed hairstyle, changed clothes, inconsistent character, "
            "extra fingers, missing fingers, deformed hands, distorted anatomy, duplicate "
            "characters, blurry face, flicker, jitter, unwanted text, watermark, logo, "
            "low resolution, frightening expression, violent content"
        )

        st.markdown(f"### 🎬 Scene {scene_no}")
        st.write("**Story / action**")
        st.write(scene_text)

        with st.expander(f"Scene {scene_no} — image prompt", expanded=True):
            st.code(image_prompt, language="text")
        with st.expander(f"Scene {scene_no} — image-to-video prompt"):
            st.code(video_prompt, language="text")
        with st.expander(f"Scene {scene_no} — negative prompt"):
            st.code(negative_prompt, language="text")

        st.text_area(
            f"Scene {scene_no} narration / dialogue ({language}) — edit this before production",
            value=scene_text,
            key=f"dialogue_{scene_no}",
            height=90,
        )

        full_output.extend([
            f"SCENE {scene_no}",
            "STORY / ACTION:",
            scene_text,
            "",
            "IMAGE PROMPT:",
            image_prompt,
            "",
            "IMAGE-TO-VIDEO PROMPT:",
            video_prompt,
            "",
            "NEGATIVE PROMPT:",
            negative_prompt,
            "",
            f"NARRATION / DIALOGUE ({language}):",
            scene_text,
            "",
            "-" * 60,
            "",
        ])

    st.divider()
    st.header("3. Download your production pack")
    st.download_button(
        "⬇️ Download complete production pack (.txt)",
        data="\n".join(full_output),
        file_name="KAKtoonworld_production_pack.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.warning(
        "Note: This app creates production prompts and organizes the story. "
        "To create actual images, voiceovers or MP4 videos, connect a compatible "
        "image/video/audio model or use local generation software."
    )

st.divider()
st.caption("KAKtoonworld AI Studio • Built for kids' cartoon production")