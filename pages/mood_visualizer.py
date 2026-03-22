import streamlit as st
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk import sent_tokenize


def ensure_nltk_data():
    for pkg in ["vader_lexicon", "punkt", "punkt_tab"]:
        try:
            nltk.data.find(f"sentiment/{pkg}" if "vader" in pkg else f"tokenizers/{pkg}")
        except LookupError:
            try:
                nltk.download(pkg, quiet=True)
            except Exception:
                pass


ensure_nltk_data()

st.title("🎭 Text Mood Visualizer")
st.markdown("Drop in any text and watch its emotional landscape unfold — each sentence painted in the color of its mood, from cool purple lows to warm golden highs.")

# --- Color helpers ---

def score_to_rgb(compound: float) -> tuple:
    """Map VADER compound score (-1..+1) to an RGB color.
    
    Negative → blue/purple, neutral → soft gray, positive → warm orange/gold.
    """
    t = (compound + 1) / 2  # normalize to 0..1
    # Cold (negative): hsl ≈ 240 (blue-purple)
    # Warm (positive): hsl ≈ 35  (orange-gold)
    # We'll interpolate in RGB space for simplicity.
    # Negative end:  rgb(90, 80, 200)   — purple-blue
    # Neutral:       rgb(180, 180, 180)  — gray
    # Positive end:  rgb(240, 165, 30)   — warm gold

    if t < 0.5:
        # Interpolate negative → neutral
        f = t / 0.5
        r = int(90 + (180 - 90) * f)
        g = int(80 + (180 - 80) * f)
        b = int(200 + (180 - 200) * f)
    else:
        # Interpolate neutral → positive
        f = (t - 0.5) / 0.5
        r = int(180 + (240 - 180) * f)
        g = int(180 + (165 - 180) * f)
        b = int(180 + (30 - 180) * f)
    return (r, g, b)


def rgb_css(rgb: tuple) -> str:
    return f"rgb({rgb[0]},{rgb[1]},{rgb[2]})"


def score_to_emoji(compound: float) -> str:
    if compound >= 0.5:
        return "😄"
    elif compound >= 0.15:
        return "🙂"
    elif compound > -0.15:
        return "😐"
    elif compound > -0.5:
        return "😟"
    else:
        return "😢"


def score_to_label(compound: float) -> str:
    if compound >= 0.5:
        return "Very Positive"
    elif compound >= 0.15:
        return "Positive"
    elif compound > -0.15:
        return "Neutral"
    elif compound > -0.5:
        return "Negative"
    else:
        return "Very Negative"


# --- Sample texts ---

SAMPLES = {
    "Choose a sample…": "",
    "🎬 Movie Review (mixed)": (
        "The cinematography was absolutely breathtaking and the score was hauntingly beautiful. "
        "However, the plot fell apart in the second act. The dialogue felt forced and unnatural. "
        "Despite that, the lead actress delivered a stunning performance that brought me to tears. "
        "The ending was disappointing and left too many questions unanswered. "
        "Overall, a visually gorgeous film that sadly lacked substance."
    ),
    "📰 News Article (escalating)": (
        "The city council met Tuesday to discuss the annual budget. "
        "Initial projections showed a modest surplus for the fiscal year. "
        "But tensions rose when the mayor proposed cutting funding for public parks. "
        "Residents packed the meeting hall, many visibly angry. "
        "Shouting erupted when a council member dismissed their concerns as overblown. "
        "Police were called to restore order after a brief scuffle near the entrance. "
        "The vote was postponed indefinitely amid the chaos."
    ),
    "📖 Story Arc (hero's journey)": (
        "Once upon a time, a young girl lived peacefully in a quiet village. "
        "One terrible night, a fire destroyed everything she had ever known. "
        "Alone and afraid, she wandered into the dark forest with nothing but hope. "
        "She stumbled and fell, crying in the mud, ready to give up. "
        "But then a stranger appeared and offered a kind hand. "
        "Together they trained, grew stronger, and forged an unbreakable bond. "
        "When the dragon finally came, she stood tall and fearless. "
        "With one mighty strike, she saved the kingdom and became a legend. "
        "The village was rebuilt, more beautiful than ever before. "
        "And she smiled, knowing she had found her true strength."
    ),
    "💼 Product Feedback (rollercoaster)": (
        "I was so excited when the package arrived! "
        "The unboxing experience was premium and well thought out. "
        "But then I noticed a scratch on the screen right out of the box. "
        "Customer support was unhelpful and kept me on hold for an hour. "
        "I was about to return it when a supervisor finally stepped in. "
        "They sent a replacement overnight, completely free of charge. "
        "The new unit is flawless and works like a dream. "
        "I'm now a loyal customer for life!"
    ),
}

# --- UI ---

sample_choice = st.selectbox("Or try a sample text:", list(SAMPLES.keys()))

text = st.text_area(
    "Paste your text here:",
    value=SAMPLES[sample_choice] if sample_choice != "Choose a sample…" else "",
    height=180,
    placeholder="Paste an article, story, speech, review — anything with emotional variation…",
)

if not text.strip():
    # Show the legend even when empty so users understand the concept
    st.markdown("---")
    st.markdown("#### How it works")
    legend_html = """
    <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-family:sans-serif;font-size:14px;">
        <span style="background:rgb(90,80,200);color:#fff;padding:4px 10px;border-radius:12px;">😢 Very Negative</span>
        <span style="background:rgb(135,130,190);color:#fff;padding:4px 10px;border-radius:12px;">😟 Negative</span>
        <span style="background:rgb(180,180,180);color:#333;padding:4px 10px;border-radius:12px;">😐 Neutral</span>
        <span style="background:rgb(210,172,105);color:#333;padding:4px 10px;border-radius:12px;">🙂 Positive</span>
        <span style="background:rgb(240,165,30);color:#333;padding:4px 10px;border-radius:12px;">😄 Very Positive</span>
    </div>
    """
    st.markdown(legend_html, unsafe_allow_html=True)
    st.caption("Every sentence is scored for emotional intensity and mapped to a color. The result is a visual fingerprint of how your text *feels* as it unfolds.")
    st.stop()


# --- Analysis ---

sia = SentimentIntensityAnalyzer()
sentences = sent_tokenize(text)

if len(sentences) == 0:
    st.warning("No sentences detected.")
    st.stop()

scores = []
for sent in sentences:
    compound = sia.polarity_scores(sent)["compound"]
    scores.append(compound)

# --- 1. Gradient Bar (the hero visual) ---

st.markdown("---")
st.subheader("🌈 Emotional Arc")
st.caption("The full mood journey of your text in a single glance — read it left to right like a timeline.")

gradient_stops = []
n = len(scores)
for i, score in enumerate(scores):
    pct = (i / max(n - 1, 1)) * 100
    rgb = score_to_rgb(score)
    gradient_stops.append(f"{rgb_css(rgb)} {pct:.1f}%")

gradient_css = ", ".join(gradient_stops)

arc_html = f"""
<div style="position:relative;margin:20px 0;">
    <div style="
        height: 48px;
        border-radius: 24px;
        background: linear-gradient(to right, {gradient_css});
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    "></div>
    <div style="display:flex;justify-content:space-between;margin-top:6px;font-size:12px;color:#888;font-family:sans-serif;">
        <span>Start</span>
        <span>End</span>
    </div>
</div>
"""
st.markdown(arc_html, unsafe_allow_html=True)

# --- 2. Waveform chart ---

st.subheader("📈 Mood Waveform")
st.caption("Each bar is one sentence. Taller bars mean stronger emotion. Watch for the peaks and valleys — that's where the story turns.")

wave_bars = []
bar_width = max(2, min(40, int(600 / n)))

for i, score in enumerate(scores):
    rgb = score_to_rgb(score)
    # Map score to bar height: -1 → 5px, 0 → 50px, +1 → 95px
    height = int(5 + ((score + 1) / 2) * 90)
    bottom_offset = 0
    emoji = score_to_emoji(score)
    tooltip = f"S{i+1}: {score:+.2f} {score_to_label(score)}"

    wave_bars.append(
        f'<div title="{tooltip}" style="'
        f"display:inline-flex;flex-direction:column;align-items:center;justify-content:flex-end;"
        f"width:{bar_width}px;height:100px;margin:0 1px;cursor:pointer;"
        f'">'
        f'<span style="font-size:10px;margin-bottom:2px;">{emoji}</span>'
        f'<div style="width:100%;height:{height}px;background:{rgb_css(rgb)};border-radius:4px 4px 0 0;'
        f'transition:height 0.3s;"></div>'
        f"</div>"
    )

wave_html = (
    '<div style="display:flex;align-items:flex-end;overflow-x:auto;padding:10px 0;'
    'border-bottom:2px solid #ddd;margin-bottom:10px;">'
    + "".join(wave_bars)
    + "</div>"
    + '<div style="display:flex;justify-content:space-between;font-size:11px;color:#aaa;font-family:sans-serif;">'
    + "<span>Sentence 1</span>"
    + f"<span>Sentence {n}</span>"
    + "</div>"
)
st.markdown(wave_html, unsafe_allow_html=True)


# --- 3. Sentence-by-sentence colored text ---

st.subheader("🔍 Sentence Breakdown")
st.caption("Zoom into the details — see exactly how each sentence contributes to the overall mood.")

view_mode = st.radio("View mode:", ["Colored text", "Detailed table"], horizontal=True)

if view_mode == "Colored text":
    colored_html = '<div style="line-height:2.2;font-size:16px;font-family:sans-serif;">'
    for i, (sent, score) in enumerate(zip(sentences, scores)):
        rgb = score_to_rgb(score)
        emoji = score_to_emoji(score)
        colored_html += (
            f'<span title="Sentence {i+1}: {score:+.2f}" style="'
            f"background-color:{rgb_css(rgb)};padding:4px 8px;border-radius:6px;"
            f'margin:2px;display:inline;cursor:help;">'
            f"{sent}</span> "
        )
    colored_html += "</div>"
    st.markdown(colored_html, unsafe_allow_html=True)
    st.caption("Hover over any sentence to reveal its exact sentiment score.")
else:
    for i, (sent, score) in enumerate(zip(sentences, scores)):
        rgb = score_to_rgb(score)
        emoji = score_to_emoji(score)
        label = score_to_label(score)
        bar_pct = int(((score + 1) / 2) * 100)

        row_html = f"""
        <div style="display:flex;align-items:center;gap:10px;padding:8px 12px;margin:4px 0;
            border-left:5px solid {rgb_css(rgb)};background:rgba({rgb[0]},{rgb[1]},{rgb[2]},0.08);
            border-radius:0 8px 8px 0;font-family:sans-serif;">
            <span style="font-size:22px;min-width:30px;text-align:center;">{emoji}</span>
            <div style="flex:1;">
                <div style="font-size:14px;margin-bottom:4px;">{sent}</div>
                <div style="display:flex;align-items:center;gap:8px;">
                    <div style="flex:1;height:6px;background:#e0e0e0;border-radius:3px;overflow:hidden;">
                        <div style="width:{bar_pct}%;height:100%;background:{rgb_css(rgb)};border-radius:3px;"></div>
                    </div>
                    <span style="font-size:11px;color:#666;min-width:90px;">{score:+.3f} · {label}</span>
                </div>
            </div>
        </div>
        """
        st.markdown(row_html, unsafe_allow_html=True)

# --- 4. Summary stats ---

st.markdown("---")
st.subheader("📊 Mood Summary")
st.caption("The numbers behind the colors — overall tone, emotional extremes, and how much the mood swings between sentences.")

avg_score = sum(scores) / len(scores)
min_score = min(scores)
max_score = max(scores)
volatility = sum(abs(scores[i] - scores[i - 1]) for i in range(1, len(scores))) / max(len(scores) - 1, 1)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Average Mood", f"{avg_score:+.3f}", delta=score_to_label(avg_score))
with col2:
    st.metric("Peak Positive", f"{max_score:+.3f}", delta=f"S{scores.index(max_score)+1}")
with col3:
    st.metric("Peak Negative", f"{min_score:+.3f}", delta=f"S{scores.index(min_score)+1}")
with col4:
    vol_label = "Volatile" if volatility > 0.4 else "Moderate" if volatility > 0.15 else "Steady"
    st.metric("Mood Volatility", f"{volatility:.3f}", delta=vol_label)

# Emotional range
range_score = max_score - min_score
if range_score > 1.0:
    range_desc = "Extreme emotional range — this text is a rollercoaster."
elif range_score > 0.5:
    range_desc = "Wide emotional range — noticeable mood shifts throughout."
elif range_score > 0.2:
    range_desc = "Moderate emotional range — some variation in tone."
else:
    range_desc = "Narrow emotional range — fairly consistent tone throughout."

st.info(f"📏 Emotional range: **{range_score:.2f}** — {range_desc}")

# --- Legend ---

st.markdown("---")
legend_html = """
<div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-family:sans-serif;font-size:13px;">
    <span style="color:#888;">Color key:</span>
    <span style="background:rgb(90,80,200);color:#fff;padding:3px 8px;border-radius:10px;">😢 Very Negative</span>
    <span style="background:rgb(135,130,190);color:#fff;padding:3px 8px;border-radius:10px;">😟 Negative</span>
    <span style="background:rgb(180,180,180);color:#333;padding:3px 8px;border-radius:10px;">😐 Neutral</span>
    <span style="background:rgb(210,172,105);color:#333;padding:3px 8px;border-radius:10px;">🙂 Positive</span>
    <span style="background:rgb(240,165,30);color:#333;padding:3px 8px;border-radius:10px;">😄 Very Positive</span>
</div>
"""
st.markdown(legend_html, unsafe_allow_html=True)

st.divider()
st.caption("🎭 Built on VADER sentiment analysis — tuned for real-world text including social media, reviews, and informal language. Each sentence is scored independently on a scale from −1 (most negative) to +1 (most positive).")
