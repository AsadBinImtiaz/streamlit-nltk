import streamlit as st

st.title("🤖 AI Text Generation")
st.markdown("Generate creative text using a small language model (DistilGPT-2)")

# Check if transformers is installed
try:
    from transformers import pipeline, set_seed
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False

if not TRANSFORMERS_AVAILABLE:
    st.error("⚠️ Transformers library not installed!")
    st.markdown("""
    To use this feature, install the required packages:
    ```bash
    pip install transformers torch
    ```
    Then restart the application.
    """)
    st.stop()

st.markdown("""
This feature uses **DistilGPT-2**, a small (82MB) language model that runs entirely on your machine.
No API keys required, completely private!
""")

# Initialize the model with caching
@st.cache_resource
def load_model():
    """Load the text generation model (cached)"""
    with st.spinner("Loading AI model (first time only, ~82MB)..."):
        try:
            generator = pipeline('text-generation', model='distilgpt2')
            return generator
        except Exception as e:
            st.error(f"Error loading model: {e}")
            return None

# Load model
generator = load_model()

if generator is None:
    st.error("Failed to load the model. Please check your internet connection and try again.")
    st.stop()

st.success("✅ Model loaded successfully!")

# User input
st.subheader("Generate Text")

prompt = st.text_area(
    "Enter a prompt to start the generation:",
    placeholder="Once upon a time in a distant galaxy...",
    height=100,
    help="The AI will continue your text based on this prompt"
)

col1, col2 = st.columns(2)

with col1:
    max_length = st.slider(
        "Maximum length (words)",
        min_value=20,
        max_value=200,
        value=50,
        step=10,
        help="How many tokens to generate"
    )

with col2:
    temperature = st.slider(
        "Creativity (temperature)",
        min_value=0.1,
        max_value=2.0,
        value=0.8,
        step=0.1,
        help="Higher = more creative but less coherent"
    )

num_return = st.selectbox(
    "Number of variations",
    options=[1, 2, 3],
    index=0,
    help="Generate multiple variations of the text"
)

# Advanced options
with st.expander("⚙️ Advanced Options"):
    top_k = st.slider(
        "Top-k sampling",
        min_value=0,
        max_value=100,
        value=50,
        help="Limits vocabulary to top k tokens (0 = disabled)"
    )
    
    top_p = st.slider(
        "Top-p (nucleus) sampling",
        min_value=0.0,
        max_value=1.0,
        value=0.95,
        step=0.05,
        help="Cumulative probability threshold"
    )
    
    seed = st.number_input(
        "Random seed (for reproducibility)",
        min_value=0,
        max_value=10000,
        value=42,
        help="Same seed = same output"
    )

generate_button = st.button("🚀 Generate Text", type="primary", use_container_width=True)

if generate_button:
    if not prompt:
        st.warning("⚠️ Please enter a prompt first!")
    else:
        with st.spinner("🤖 AI is thinking..."):
            try:
                # Set seed for reproducibility
                set_seed(seed)
                
                # Generate text
                results = generator(
                    prompt,
                    max_length=max_length,
                    num_return_sequences=num_return,
                    temperature=temperature,
                    top_k=top_k if top_k > 0 else None,
                    top_p=top_p,
                    do_sample=True,
                    pad_token_id=generator.tokenizer.eos_token_id
                )
                
                st.success(f"✅ Generated {len(results)} variation(s)!")
                
                # Display results
                st.divider()
                st.subheader("Generated Text")
                
                for idx, result in enumerate(results, 1):
                    generated_text = result['generated_text']
                    
                    if num_return > 1:
                        st.markdown(f"### Variation {idx}")
                    
                    # Highlight the original prompt
                    prompt_length = len(prompt)
                    original = generated_text[:prompt_length]
                    generated = generated_text[prompt_length:]
                    
                    html_output = f"""
                    <div style="padding: 20px; border-radius: 10px; background-color: #f0f2f6; margin-bottom: 20px;">
                        <div style="margin-bottom: 10px;">
                            <span style="background-color: #e3f2fd; padding: 2px 6px; border-radius: 3px; font-size: 12px;">
                                YOUR PROMPT
                            </span>
                        </div>
                        <p style="margin: 10px 0; line-height: 1.8;">
                            <span style="background-color: #fff3cd; padding: 2px 4px; border-radius: 3px;">{original}</span><span style="color: #1976d2; font-weight: 500;">{generated}</span>
                        </p>
                        <div style="margin-top: 10px; font-size: 12px; color: #666;">
                            📊 Length: {len(generated_text.split())} words | 
                            🎲 Temperature: {temperature} | 
                            🌱 Seed: {seed}
                        </div>
                    </div>
                    """
                    st.markdown(html_output, unsafe_allow_html=True)
                    
                    # Copy button
                    st.text_area(
                        f"Copy text (Variation {idx})" if num_return > 1 else "Copy generated text",
                        generated_text,
                        height=100,
                        key=f"copy_{idx}"
                    )
                    
                    if idx < len(results):
                        st.divider()
                
            except Exception as e:
                st.error(f"Error generating text: {str(e)}")
                st.info("Try reducing the max length or adjusting other parameters.")

# Information section
st.divider()
st.subheader("💡 Tips for Better Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Prompt Writing:**
    - Be specific and clear
    - Start with complete sentences
    - Provide context
    - Use proper grammar
    
    **Examples:**
    - "The scientist discovered that"
    - "In the year 2050, technology"
    - "Once upon a time, there was"
    """)

with col2:
    st.markdown("""
    **Parameter Guide:**
    - **Temperature**: 0.7-0.9 for creative writing
    - **Temperature**: 0.3-0.5 for factual text
    - **Max Length**: 50-100 for short texts
    - **Top-k**: 40-50 for balanced results
    - **Top-p**: 0.9-0.95 for quality
    """)

# Model information
with st.expander("ℹ️ About the Model"):
    st.markdown("""
    ### DistilGPT-2
    
    **Model Details:**
    - Size: ~82MB (very small!)
    - Parameters: 82M
    - Based on: GPT-2 (distilled version)
    - Training: English text from the internet
    
    **Capabilities:**
    - Creative writing
    - Story continuation
    - Text completion
    - Dialogue generation
    
    **Limitations:**
    - May generate inconsistent text
    - Limited context understanding
    - Can produce repetitive output
    - English only
    
    **Privacy:**
    - Runs 100% locally
    - No data sent to external servers
    - No API keys required
    - Completely private
    
    **Source:** [HuggingFace - DistilGPT-2](https://huggingface.co/distilgpt2)
    """)

st.divider()
st.caption("🤖 Powered by DistilGPT-2 from HuggingFace Transformers")
