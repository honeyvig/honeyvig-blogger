# Integrating Image-To-Text And Text-To-Speech Models

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2024-08-01T06:14:00.000-07:00
- **Last updated:** 2024-09-04T21:53:00.550-07:00
- **Labels:** AI, Techniques, Tools
- **Original article:** [https://honeyvig.blogspot.com/2024/08/integrating-image-to-text-and-text-to.html](https://honeyvig.blogspot.com/2024/08/integrating-image-to-text-and-text-to.html)
- **Blogger post ID:** `922003309534109600`

---

built
 an app that integrates vision language models (VLMs) and text-to-speech
 (TTS) AI technologies to describe images audibly with speech. This
audio description tool can be a big help for people with sight
challenges to understand what’s in an image. But how this does it even
work? Joas explains how these AI systems work and their potential uses,
including how he built the app and ways to further improve it.

Audio
 descriptions involve narrating contextual visual information in images
or videos, improving user experiences, especially for those who rely on
audio cues.

At the core of audio description technology are two crucial components: the **description** and the **audio**.
 The description involves understanding and interpreting the visual
content of an image or video, which includes details such as actions,
settings, expressions, and any other relevant visual information.
Meanwhile, the audio component converts these descriptions into spoken
words that are clear, coherent, and natural-sounding.

So, here’s something we can do: **build an app that generates and announces audio descriptions**.
 The app can integrate a pre-trained vision-language model to analyze
image inputs, extract relevant information, and generate accurate
descriptions. These descriptions are then converted into speech using
text-to-speech technology, providing a seamless and engaging audio
experience.

[![Image audio captioning app. The application provides audio descriptions for images. A file upload field is displayed on the left, and a space for generated audio is displayed on the right.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/1-image-audio-captioning-app.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/1-image-audio-captioning-app.png)The
 app allows users to upload an image file, which it uses to generate a
text description of the image before turning that into an audio file
that announces the description. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/1-image-audio-captioning-app.png))

By
 the end of this tutorial, you will gain a solid grasp of the components
 that are used to build audio description tools. We’ll spend time
discussing what VLM and TTS models are, as well as many examples of them
 and tooling for integrating them into your work.

When we finish,
you will be ready to follow along with a second tutorial in which we
level up and build a chatbot assistant that you can interact with to get
 more insights about your images or videos.

## Vision-Language Models: An Introduction [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#vision-language-models-an-introduction)

VLMs are a form of artificial intelligence that can understand and learn from visuals and linguistic modalities.

[![Image illustrating four different tasks a vision-language model can handle, such as Visual QA, object localization in an image.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/2-four-tasks-vision-language-model-can-handle.jpg)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/2-four-tasks-vision-language-model-can-handle.jpg)Vision Language Models tasks. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/2-four-tasks-vision-language-model-can-handle.jpg))

They
 are trained on vast amounts of data that include images, videos, and
text, allowing them to learn patterns and relationships between these
modalities. In simple terms, a VLM can look at an image or video and
generate a corresponding text description that accurately matches the
visual content.

VLMs typically consist of three main components:

- An **image model** that extracts meaningful visual information,

- A **text model** that processes and understands natural language,

- A **fusion mechanism** that combines the representations learned by the image and text models, enabling cross-modal interactions.

Generally speaking, the **image model**
 — also known as the vision encoder — extracts visual features from
input images and maps them to the language model’s input space, creating
 visual tokens. The **text model** then processes and
understands natural language by generating text embeddings. Lastly,
these visual and textual representations are combined through the **fusion mechanism**, allowing the model to integrate visual and textual information.

VLMs
 bring a new level of intelligence to applications by bridging visual
and linguistic understanding. Here are some of the applications where
VLMs shine:

- **Image captions**: VLMs can provide
 automatic descriptions that enrich user experiences, improve
searchability, and even enhance visuals for vision impairments.

- **Visual answers to questions**:
 VLMs could be integrated into educational tools to help students learn
more deeply by allowing them to ask questions about visuals they
encounter in learning materials, such as complex diagrams and
illustrations.

- **Document analysis**: VLMs can
streamline document review processes, identifying critical information
in contracts, reports, or patents much faster than reviewing them
manually.

- **Image search**: VLMs could open up the
ability to perform reverse image searches. For example, an e-commerce
site might allow users to upload image files that are processed to
identify similar products that are available for purchase.

- **Content moderation**:
 Social media platforms could benefit from VLMs by identifying and
removing harmful or sensitive content automatically before publishing
it.

- **Robotics**: In industrial settings, robots
equipped with VLMs can perform quality control tasks by understanding
visual cues and describing defects accurately.

This is
merely an overview of what VLMs are and the pieces that come together to
 generate audio descriptions. To get a clearer idea of how VLMs work,
let’s look at a few real-world examples that leverage VLM processes.

Meet **[“TypeScript in 50 Lessons”](https://www.smashingmagazine.com/printed-books/typescript-in-50-lessons/)**, our shiny new guide to TypeScript. With detailed **code walkthroughs**, hands-on examples and common gotchas. For developers who know enough **JavaScript** to be dangerous.

[Jump to table of contents ↬](https://www.smashingmagazine.com/printed-books/typescript-in-50-lessons/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/c2f2c6d6-4e85-449a-99f5-58bd053bc846/typescript-shop-cover-opt.png)](https://www.smashingmagazine.com/printed-books/typescript-in-50-lessons/)

## VLM Examples [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#vlm-examples)

Based
 on the use cases we covered alone, you can probably imagine that VLMs
come in many forms, each with its unique strengths and applications. In
this section, we will look at a few examples of VLMs that can be used
for a variety of different purposes.

### IDEFICS [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#idefics)

**IDEFICS** is an open-access model inspired by Deepmind’s [Flamingo](https://arxiv.org/abs/2204.14198),
 designed to understand and generate text from images and text inputs.
It’s similar to OpenAI’s GPT-4 model in its multimodal capabilities but
is built entirely from publicly available data and models.

[![Hugging Face logo above a user prompt to write a poem based on two provided image files and the generated poem displayed below](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/3-idefics.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/3-idefics.png)IDEFICS can generate different types of content, including poetry, from the contents of an image file. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/3-idefics.png))

IDEFICS
 is trained on public data and models — like LLama V1 and Open Clip —
and comes in two versions: the base and instructed versions, each
available in [9 billion](https://huggingface.co/HuggingFaceM4/idefics-9b-instruct) and [80 billion](https://huggingface.co/HuggingFaceM4/idefics-80b-instruct) parameter sizes.

The
 model combines two pre-trained unimodal models (for vision and
language) with newly added Transformer blocks that allow it to bridge
the gap between understanding images and text. It’s trained on a mix of
image-text pairs and multimodal web documents, enabling it to handle a
wide range of visual and linguistic tasks. As a result, IDEFICS can
answer questions about images, provide detailed descriptions of visual
content, generate stories based on a series of images, and function as a
 pure language model when no visual input is provided.

### PaliGemma [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#paligemma)

[PaliGemma](https://huggingface.co/blog/paligemma) is an advanced VLM that draws inspiration from [PaLI-3](https://arxiv.org/abs/2310.09199) and leverages open-source components like the [SigLIP](https://huggingface.co/google/siglip-so400m-patch14-384) vision model and the [Gemma](https://ai.google.dev/gemma) language model.

[![Web form with an uploaded image of two birds on a windowsill on the left and a generated caption on the right, including two buttons, one to run the app and another to clear the output.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/4-paligemma-model.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/4-paligemma-model.png)Google’s PaliGemma model used to generate image captions. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/4-paligemma-model.png))

Designed
 to process both images and textual input, PaliGemma excels at
generating descriptive text in multiple languages. Its capabilities
extend to a variety of tasks, including image captioning, answering
questions from visuals, reading text, detecting subjects in images, and
segmenting objects displayed in images.

The core architecture of
PaliGemma includes a Transformer decoder paired with a Vision
Transformer image encoder that boasts an impressive 3 *billion* parameters. The text decoder is derived from [Gemma-2B](https://huggingface.co/google/gemma-2b), while the image encoder is based on [SigLIP-So400m/14](https://huggingface.co/google/siglip-so400m-patch14-384).

[![Illustrating PaliGemma’s task flow from image input to linear projection to concatenation tokens to Gemma processing to the final generated text output.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/5-paligemma-architecture.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/5-paligemma-architecture.png)PaliGemma architecture. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/5-paligemma-architecture.png))

Through
 training methods similar to PaLI-3, PaliGemma achieves exceptional
performance across numerous vision-language challenges.

PaliGemma is offered in two distinct sets:

- **General Purpose Models (PaliGemma):** These pre-trained models are designed for fine-tuning a wide array of tasks, making them ideal for practical applications.

- **Research-Oriented Models (PaliGemma-FT):** Fine-tuned on specific research datasets, these models are tailored for deep research on a range of topics.

### Phi-3-Vision-128K-Instruct [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#phi-3-vision-128k-instruct)

The [Phi-3-Vision-128K-Instruct](https://huggingface.co/microsoft/Phi-3-vision-128k-instruct)
 model is a Microsoft-backed venture that combines text and vision
capabilities. It’s built on a dataset of high-quality, reasoning-dense
data from both text and visual sources. Part of the Phi-3 family, the
model has a context length of 128K, making it suitable for a range of
applications.

You might decide to use Phi-3-Vision-128K-Instruct
in cases where your application has limited memory and computing power,
thanks to its **relatively lightweight** that helps with
latency. The model works best for generally understanding images,
recognizing characters in text, and describing charts and tables.

### Yi Vision Language (Yi-VL) [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#yi-vision-language-yi-vl)

[Yi-VL](https://huggingface.co/01-ai/Yi-VL-34B) is an open-source AI model developed by [01-ai](https://www.01.ai/)
 that can have multi-round conversations with images by reading text
from images and translating it. This model is part of the Yi LLM series
and has two versions: [6B](https://huggingface.co/01-ai/Yi-VL-6B) and [34B](https://huggingface.co/01-ai/Yi-VL-34B).

What distinguishes Yi-VL from other models is its **ability to carry a conversation**,
 whereas other models are typically limited to a single text input.
Plus, it’s bilingual making it more versatile in a variety of language
contexts.

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-react.svg)

Leverage robust data-fetching and optimized bundle size with the KendoReact Server Data Grid

            Try now](https://bit.ly/SB_March_KendoUI)

## Finding And Evaluating VLMs [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#finding-and-evaluating-vlms)

There
 are many, many VLMs and we only looked at a few of the most notable
offerings. As you commence work on an application with image-to-text
capabilities, you may find yourself wondering where to look for VLM
options and how to compare them.

There are two resources in the
Hugging Face community you might consider using to help you find and
compare VLMs. I use these regularly and find them incredibly useful in
my work.

### Vision Arena [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#vision-arena)

[Vision Arena](https://huggingface.co/spaces/WildVision/vision-arena) is a leaderboard that ranks VLMs based on anonymous user voting and reviews. But what makes it great is the fact that you can **compare any two models side-by-side** for yourself to find the best fit for your application.

And when you compare two models, you can contribute your own anonymous votes and reviews for others to lean on as well.

[![A set of filters for searching vision-language models followed by a space to compare two models side-by-side using the same image file as a prompt.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/6-vision-arena-leaderboard.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/6-vision-arena-leaderboard.png)Vision Arena leaderboard. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/6-vision-arena-leaderboard.png))
### OpenVLM Leaderboard [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#openvlm-leaderboard)

[OpenVLM](https://huggingface.co/spaces/opencompass/open_vlm_leaderboard)
 is another leaderboard hosted on Hugging Face for getting technical
specs on different models. What I like about this resource is the wealth
 of metrics for evaluating VLMs, including the speed and accuracy of a
given VLM.

Further, OpenVLM lets you filter models by size, type
of license, and other ranking criteria. I find it particularly useful
for finding VLMs I might have overlooked or new ones I haven’t seen yet.

[![A set of filters to search vision-language models.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/7-openvlm-leaderboard.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/7-openvlm-leaderboard.png)OpenVLM leaderboard. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/7-openvlm-leaderboard.png))
## Text-To-Speech Technology [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#text-to-speech-technology)

Earlier,
 I mentioned that the app we are about to build will use vision-language
 models to generate written descriptions of images, which are then read
aloud. The technology that handles converting text to audio speech is
known as text-to-speech synthesis or simply **text-to-speech (TTS)**.

TTS
 converts written text into synthesized speech that sounds natural. The
goal is to take published content, like a blog post, and read it out
loud in a realistic-sounding human voice.

So, how does TTS work? First, it breaks down text into the smallest units of sound, called **phonemes**,
 and this process allows the system to figure out proper word
pronunciations. Next, AI enters the mix, including deep learning
algorithms trained on hours of human speech data. This is how we get the
 app to mimic human speech patterns, tones, and rhythms — all the things
 that make for “natural” speech. The AI component is key as it elevates a
 voice from robotic to something with personality. Finally, the system
combines the phoneme information with the AI-powered digital voice to
render the fully expressive speech output.

The result is
automatically generated speech that sounds fairly smooth and natural.
Modern TTS systems are extremely advanced in that they can replicate
different tones and voice inflections, work across languages, and
understand context. This naturalness makes TTS **ideal for humanizing interactions with technology**, like having your device read text messages out loud to you, just like Apple’s Siri or Microsoft’s Cortana.

## TTS Examples [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#tts-examples)

Based
 on the use cases we covered alone, you can probably imagine that VLMs
come in many forms, each with its unique strengths and applications. In
this section, we will look at a few examples of VLMs that can be used
for a variety of different purposes.

Just as we took a moment to
review existing vision language models, let’s pause to consider some of
the more popular TTS resources that are available.

### Bark [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#bark)

Straight from Bark’s model card in Hugging Face:

“Bark is a transformer-based text-to-audio model created by [Suno](https://www.suno.ai/).
 Bark can generate highly realistic, multilingual speech as well as
other audio — including music, background noise, and simple sound
effects. The model can also produce nonverbal communication, like
laughing, sighing, and crying. To support the research community, we are
 providing access to pre-trained model checkpoints ready for inference.”

The
 non-verbal communication cues are particularly interesting and a
distinguishing feature of Bark. Check out the various things Bark can do
 to communicate emotion, pulled directly from the model’s [GitHub repo](https://github.com/suno-ai/bark?tab=readme-ov-file#%EF%B8%8F-details):

- `[laughter]`

- `[laughs]`

- `[sighs]`

- `[music]`

- `[gasps]`

- `[clears throat]`

This
 could be cool or creepy, depending on how it’s used, but reflects the
sophistication we’re working with. In addition to laughing and gasping,
Bark is different in that it **doesn’t work with phonemes like a typical TTS model**:

“It
 is not a conventional TTS model but instead a fully generative
text-to-audio model capable of deviating in unexpected ways from any
given script. Different from previous approaches, the input text prompt
is converted directly to audio without the intermediate use of phonemes.
 It can, therefore, generalize to arbitrary instructions beyond speech,
such as music lyrics, sound effects, or other non-speech sounds.”

# 🐶 Bark

[![Article image](https://img.shields.io/github/stars/suno-ai/bark?style=social)](https://github.com/suno-ai/bark)
[![Article image](https://dcbadge.vercel.app/api/server/J2B2vsjKuE?compact=true&style=flat)](https://discord.gg/J2B2vsjKuE)
[![Duplicate Space](https://img.shields.io/badge/-Duplicate%20Space%20to%20skip%20the%20queue-blue?labelColor=white&style=flat&logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAAXNSR0IArs4c6QAAAP5JREFUOE+lk7FqAkEURY+ltunEgFXS2sZGIbXfEPdLlnxJyDdYB62sbbUKpLbVNhyYFzbrrA74YJlh9r079973psed0cvUD4A+4HoCjsA85X0Dfn/RBLBgBDxnQPfAEJgBY+A9gALA4tcbamSzS4xq4FOQAJgCDwV2CPKV8tZAJcAjMMkUe1vX+U+SMhfAJEHasQIWmXNN3abzDwHUrgcRGmYcgKe0bxrblHEB4E/pndMazNpSZGcsZdBlYJcEL9Afo75molJyM2FxmPgmgPqlWNLGfwZGG6UiyEvLzHYDmoPkDDiNm9JR9uboiONcBXrpY1qmgs21x1QwyZcpvxt9NS09PlsPAAAAAElFTkSuQmCC&logoWidth=14)](https://huggingface.co/spaces/suno/bark?duplicate=true)

Bark is a universal text-to-audio model created by [Suno](www.suno.ai),
with code publicly available [here](https://github.com/suno-ai/bark).
Bark can generate highly realistic, multilingual speech as well as other
 audio - including music, background noise and simple sound effects.
This demo should be used for research purposes only. Commercial use is
strictly prohibited. The model output is not censored and the authors do
 not endorse the opinions in the generated content. Use at your own
risk.

 Input Text

 Acoustic Prompt

Speaker 1 (en)

 Generated Audio

 Examples

Input Text Acoustic Prompt

Please surprise me and speak in whatever voice you enjoy. Vielen Dank und Gesundheit!

Unconditional

Hello, my name is Suno. And, uh — and I like pizza. [laughs] But I also have other interests such as playing tic tac toe.

Speaker 1 (en)

Buenos días Miguel. Tu colega piensa que tu alemán es extremadamente malo. But I suppose your english isn't terrible.

Speaker 0 (es)

## 🌎 Foreign Language

Bark supports various languages out-of-the-box and automatically
determines language from input text. When prompted with code-switched
text, Bark will even attempt to employ the native accent for the
respective languages in the same voice.

Try the prompt:

```text
`Buenos días Miguel. Tu colega piensa que tu alemán es extremadamente malo. But I suppose your english isn't terrible.
`
```

## 🤭 Non-Speech Sounds

Below is a list of some known non-speech sounds, but we are finding
more every day. Please let us know if you find patterns that work
particularly well on Discord!

- [laughter]

- [laughs]

- [sighs]

- [music]

- [gasps]

- [clears throat]

- — or … for hesitations

- ♪ for song lyrics

- capitalization for emphasis of a word

- MAN/WOMAN: for bias towards speaker

Try the prompt:

```text
`" [clears throat] Hello, my name is Suno. And, uh — and I like pizza. [laughs] But I also have other interests such as... ♪ singing ♪."
`
```

## 🎶 Music

Bark can generate all types of audio, and, in principle, doesn’t see a
 difference between speech and music. Sometimes Bark chooses to generate
 text as music, but you can help it out by adding music notes around
your lyrics.

Try the prompt:

```text
`♪ In the jungle, the mighty jungle, the lion barks tonight ♪
`
```

## 🧬 Voice Cloning

Bark has the capability to fully clone voices - including tone,
pitch, emotion and prosody. The model also attempts to preserve music,
ambient noise, etc. from input audio. However, to mitigate misuse of
this technology, we limit the audio history prompts to a limited set of
Suno-provided, fully synthetic options to choose from.

## 👥 Speaker Prompts

You can provide certain speaker prompts such as NARRATOR, MAN, WOMAN,
 etc. Please note that these are not always respected, especially if a
conflicting audio history prompt is given.

Try the prompt:

```text
`WOMAN: I would like an oatmilk latte please.
MAN: Wow, that's expensive!
`
```

## Details

Bark model by [Suno](https://suno.ai/), including official [code](https://github.com/suno-ai/bark)
 and model weights. Gradio demo supported by 🤗 Hugging Face. Bark is
licensed under a non-commercial license: CC-BY 4.0 NC, see details on [GitHub](https://github.com/suno-ai/bark).

### Coqui [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#coqui)

[**Coqui/XTTS-v2**](https://huggingface.co/coqui/XTTS-v2)
 can clone voices in different languages. All it needs for training is a
 short six-second clip of audio. This means the model can be used to
translate audio snippets from one language into another while
maintaining the same voice.

At the time of writing, Coqui
currently supports 16 languages, including English, Spanish, French,
German, Italian, Portuguese, Polish, Turkish, Russian, Dutch, Czech,
Arabic, Chinese, Japanese, Hungarian, and Korean.

## ![Article image](https://raw.githubusercontent.com/coqui-ai/TTS/main/images/coqui-log-green-TTS.png)

This demo is currently running **XTTS v2.0.3** [XTTS](https://huggingface.co/coqui/XTTS-v2)
 is a multilingual text-to-speech and voice-cloning model. This demo
features zero-shot voice cloning, however, you can fine-tune XTTS for
better results. Leave a star 🌟 on Github [🐸TTS](https://github.com/coqui-ai/TTS), where our open-source inference and training code lives.

Supported languages: Arabic: ar, Brazilian Portuguese: pt , Mandarin
Chinese: zh-cn, Czech: cs, Dutch: nl, English: en, French: fr, German:
de, Italian: it, Polish: pl, Russian: ru, Spanish: es, Turkish: tr,
Japanese: ja, Korean: ko, Hungarian: hu, Hindi: hi

![Article image](https://static.scarf.sh/a.png?x-pxid=0d00920c-8cc9-4bf3-90f2-a615797e5f59)

|                                 |                                         |
| ------------------------------- | --------------------------------------- |
| 🐸💬 **CoquiTTS**                | [![Article image](https://img.shields.io/github/stars/coqui-ai/TTS?style=social)](https://github.com/coqui-ai/TTS)|
| 💼 **Documentation**            |
[ReadTheDocs](https://tts.readthedocs.io/en/latest/)
| 👩‍💻 **Questions**                | [GitHub
Discussions](https://github.com/coqui-ai/TTS/discussions) |
| 🗯 **Community**         |
[![Dicord](https://img.shields.io/discord/1037326658807533628?color=%239B59B6&label=chat%20on%20discord)](https://discord.gg/5eXr5seRrv)
  |

 Text Prompt

One or two sentences at a time is better. Up to 200 text characters.

 Language

Select an output language for the synthesised speech

en

 Reference Audio

 Use Microphone for Reference

Notice: Microphone input may not work properly under traffic

Use Microphone

This check can improve output if your microphone or reference voice is noisy

Cleanup Reference Voice

Check to disable language auto-detection

Do not use language auto-detect

I agree to the terms of the CPML: https://coqui.ai/cpml

Agree

 Waveform Visual

 Synthesised Audio

 Metrics

 Reference Audio Used

 Examples

Text Prompt Language Reference Audio Use Microphone Cleanup Reference Voice Do not use language auto-detect Agree

Once when I was six years old I saw a magnificent picture

en

female.wav

false

false

false

true

Lorsque j'avais six ans j'ai vu, une fois, une magnifique image

fr

male.wav

false

false

false

true

Als ich sechs war, sah ich einmal ein wunderbares Bild

de

female.wav

false

false

false

true

Cuando tenía seis años, vi una vez una imagen magnífica

es

male.wav

false

false

false

true

Quando eu tinha seis anos eu vi, uma vez, uma imagem magnífica

pt

female.wav

false

false

false

true

Kiedy miałem sześć lat, zobaczyłem pewnego razu wspaniały obrazek

pl

male.wav

false

false

false

true

Un tempo lontano, quando avevo sei anni, vidi un magnifico disegno

it

female.wav

false

false

false

true

Bir zamanlar, altı yaşındayken, muhteşem bir resim gördüm

tr

female.wav

false

false

false

true

Когда мне было шесть лет, я увидел однажды удивительную картинку

ru

female.wav

false

false

false

true

Toen ik een jaar of zes was, zag ik op een keer een prachtige plaat

nl

male.wav

false

false

false

true

Pages:

### Parler-TTS [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#parler-tts)

[Parler-TTS](https://huggingface.co/parler-tts/parler-tts-mini-expresso) excels at generating high-quality, natural-sounding speech in the style of a given speaker. In other words, it **replicates a person’s voice**.
 This is where many folks might draw an ethical line because techniques
like this can be used to essentially imitate a real person, even without
 their consent, in a process known as [“deepfake”](https://mitsloan.mit.edu/ideas-made-to-matter/deepfakes-explained) and the consequences can range from benign impersonations to [full-on phishing attacks](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3523329/nsa-us-federal-agencies-advise-on-deepfake-threats/).

But
 that’s not really the aim of Parler-TTS. Rather, it’s good in contexts
that require personalized and natural-sounding speech generation, such
as voice assistants and possibly even accessibility tooling to aid
visual impairments by announcing content.

#
                  Parler-TTS 🗣️

[Parler-TTS](https://github.com/huggingface/parler-tts) is a training and inference library for
        high-fidelity text-to-speech (TTS) models. The model demonstrated here, [Parler-TTS Mini v0.1](https://huggingface.co/parler-tts/parler_tts_mini_v0.1),

        is the first iteration model trained using 10k hours of narrated
 audiobooks. It generates high-quality speech
        with features that can be controlled using a simple text prompt
(e.g. gender, background noise, speaking rate, pitch and reverberation).

Tips for ensuring good generation:

- Include the term "very clear audio" to generate the
highest quality audio, and "very noisy audio" for high levels of
background noise

- Punctuation can be used to control the prosody of the generations, e.g. use commas to add small breaks in speech

- The remaining speech features (gender, speaking rate, pitch and reverberation) can be controlled directly through the prompt

 Input Text

 Description

 Parler-TTS generation

 Examples

Input Text Description

Remember
 - this is only the first iteration of the model! To improve the prosody
 and naturalness of the speech further, we're scaling up the amount of
training data by a factor of five times.

A
 male speaker with a low-pitched voice delivering his words at a fast
pace in a small, confined space with a very clear audio and an animated
tone.

'This is the best time of my life, Bartley,' she said happily.

A
 female speaker with a slightly low-pitched, quite monotone voice
delivers her words at a slightly faster-than-average pace in a confined
space with very clear audio.

Montrose
 also, after having experienced still more variety of good and bad
fortune, threw down his arms, and retired out of the kingdom.

A
 male speaker with a slightly high-pitched voice delivering his words at
 a slightly slow pace in a small, confined space with a touch of
background noise and a quite monotone tone.

Montrose
 also, after having experienced still more variety of good and bad
fortune, threw down his arms, and retired out of the kingdom.

A
 male speaker with a low-pitched voice delivers his words at a fast pace
 and an animated tone, in a very spacious environment, accompanied by
noticeable background noise.

To improve the prosody and naturalness of the speech further,
 we're scaling up the amount of training data to 50k hours of speech.
        The v1 release of the model will be trained on this data, as
well as inference optimisations, such as flash attention
        and torch compile, that will improve the latency by 2-4x. If you
 want to find out more about how this model was trained and even
fine-tune it yourself, check-out the
        [Parler-TTS](https://github.com/huggingface/parler-tts) repository on GitHub.

The Parler-TTS codebase and its associated checkpoints are licensed under [Apache 2.0](https://github.com/huggingface/parler-tts?tab=Apache-2.0-1-ov-file#readme).

### TTS Arena Leaderboard [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#tts-arena-leaderboard)

Do
 you know how I shared the OpenVLM Leaderboard for finding and comparing
 vision language models? Well, there’s an equivalent leadership for TTS
models as well over at the Hugging Face community called [TTS Arena](https://huggingface.co/spaces/TTS-AGI/TTS-Arena).

TTS
 models are ranked by the “naturalness” of their voices, with the most
natural-sounding models ranked first. Developers like you and me vote
and provide feedback that influences the rankings.

[![Showing the top 12 texts-to-speech models according to user votes and ratings.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/8-text-to-speech-model-leaderboard.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/8-text-to-speech-model-leaderboard.png)Text-to-Speech Model leaderboard. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/8-text-to-speech-model-leaderboard.png))
## TTS API Providers [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#tts-api-providers)

What
 we just looked at are TTS models that are baked into whatever app we’re
 making. However, some models are consumable via API, so it’s possible
to get the benefits of a TTS model without the added bloat if a
particular model is made available by an API provider.

Whether you
 decide to bundle TTS models in your app or integrate them via APIs is
totally up to you. There is no right answer as far as saying one method
is better than another — it’s more about the app’s requirements and
whether the dependability of a baked-in model is worth the memory hit or
 vice-versa.

All that being said, I want to call out a handful of TTS API providers for you to keep in your back pocket.

### ElevenLabs [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#elevenlabs)

[ElevenLab](https://elevenlabs.io/text-to-speech)[s offers a TTS API](https://elevenlabs.io/text-to-speech)
 that uses neural networks to make voices sound natural. Voices can be
customized for different languages and accents, leading to realistic,
engaging voices.

[Try the model out for yourself on the ElevenLabs site](https://elevenlabs.io/text-to-speech). You can enter a block of text and choose from a wide variety of voices that read the submitted text aloud.

### Colossyan [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#colossyan)

[Colossyan’s text-to-speech API](https://www.colossyan.com/text-to-speech)
 converts text into natural-sounding voice recordings in over 70
languages and accents. From there, the service allows you to match the
audio to an avatar to produce something like a complete virtual
presentation based on your voice — or someone else’s.

[![App interface with a user prompt on the left and a virtual avatar of a woman in glasses standing in front of a slide presentation saying Welcome to my wonderful AI video.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/9-colossyan-studio.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/9-colossyan-studio.png)Colossyan Studio. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/9-colossyan-studio.png))

Once
 again, this is encroaching on deepfake territory, but it’s really
interesting to think of Colossyan’s service as a virtual casting call
for actors to perform off a script.

#### Murf.ai [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#murf-ai)

[Murf.ai](https://murf.ai/studio/login)
 is yet another TTS API designed to generate voiceovers based on real
human voices. The service provides a slew of premade voices you can use
to generate audio for anything from explainer videos and audiobooks to
course lectures and entire podcast episodes.

[![A row of eight illustrated people with labels for each person based on what they do, such as educator, marketer, author, and podcaster.](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/10-examples-murfai-voice-options.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/10-examples-murfai-voice-options.png)Examples of Murf.ai voice options. ([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/10-examples-murfai-voice-options.png))
#### Amazon Polly [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#amazon-polly)

Amazon has its own TTS API called [Polly](https://aws.amazon.com/polly/). You can [customize the voices](https://aws.amazon.com/blogs/machine-learning/create-audio-for-content-in-multiple-languages-with-the-same-tts-voice-persona-in-amazon-polly/) using lexicons and [Speech Synthesis Markup](https://cloud.google.com/text-to-speech/docs/ssml) (SSML) tags for establishing speaking styles with affordances for adjusting things like pitch, speed, and volume.

#### PlayHT [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#playht)

The [PlayHT TTS API](https://docs.play.ht/reference/api-getting-started) generates speech in 142 languages. Type what you want it to say, pick a voice, and download the output as an MP3 or WAV file.

[![PlayHT interface](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/11-playht.png)](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/11-playht.png)([Large preview](https://files.smashing.media/articles/integrating-image-to-text-and-text-to-speech-models-part1/11-playht.png))

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## Demo: Building An Image-to-Audio Interface [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#demo-building-an-image-to-audio-interface)

So far, we have discussed the two primary components for generating audio from text: **vision-language models** and **text-to-speech models**.
 We’ve covered what they are, where they fit into the process of
generating real-sounding speech, and various examples of each model.

Now,
 it’s time to apply those concepts to the app we are building in this
tutorial (and will improve in a second tutorial). We will use a VLM so
the app can glean meaning and context from images, a TTS model to
generate speech that mimics a human voice, and then integrate our work
into a user interface for submitting images that will lead to generated
speech output.

I have decided to base our work on a VLM by Salesforce called [BLIP](https://huggingface.co/Salesforce/blip-image-captioning-large), a TTS model from Kakao Enterprise called [VITS](https://huggingface.co/spaces/kakao-enterprise/vits), and [Gradio](https://libraries.io/pypi/gradio) as a framework for the design interface. [I’ve covered Gradio extensively in other articles](https://www.smashingmagazine.com/author/joas-pambou/),
 but the gist is that it is a Python library for building web interfaces
 — only it offers built-in tools for working with machine learning
models that make Gradio ideal for a tutorial like this.

You can
use completely different models if you like. The whole point is less
about the intricacies of a particular model than it is to demonstrate **how the pieces generally come together**.

Oh, and one more detail worth noting: I am working with the code for all of this in [Google Collab](https://colab.google).
 I’m using it because it’s hosted and ideal for demonstrations like
this. But you can certainly work in a more traditional IDE, like VS
Code.

### Installing Libraries [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#installing-libraries)

First, we need to install the necessary libraries:

```text
`#python
!pip install gradio pillow transformers scipy numpy
`
```

We can upgrade the transformers library to the latest version if we need to:

```text
`#python
!pip install --upgrade transformers
`
```

Not sure if you need to upgrade? Here’s how to check the current version:

```text
`#python
import transformers
print(transformers.__version__)
`
```

OK, now we are ready to import the libraries:

```text
`#python
import gradio as gr
from PIL import Image
from transformers import pipeline
import scipy.io.wavfile as wavfile
import numpy as np
`
```

These libraries will help us process images, use models on the Hugging Face hub, handle audio files, and build the UI.

### Creating Pipelines [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#creating-pipelines)

Since we will pull our models directly from Hugging Face’s [model hub](https://huggingface.co/docs/hub/models-the-hub), we can tap into them using [pipelines](https://huggingface.co/docs/transformers/main_classes/pipelines).
 This way, we’re working with an API for tasks that involve natural
language processing and computer vision without carrying the load in the
 app itself.

We set up our pipeline like this:

```text
`#python
caption_image = pipeline("image-to-text", model="Salesforce/blip-image-captioning-large")
`
```

This
 establishes a pipeline for us to access BLIP for converting images into
 textual descriptions. Again, you could establish a pipeline for any
other model in the Hugging Face hub.

We’ll need a pipeline connected to our TTS model as well:

```text
`#python
Narrator = pipeline("text-to-speech", model="kakao-enterprise/vits-ljs")
`
```

Now, we have a pipeline where we can pass our image text to be converted into natural-sounding speech.

### Converting Text to Speech [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#converting-text-to-speech)

What
 we need now is a function that handles the audio conversion. Your code
will differ depending on the TTS model in use, but here is how I
approached the conversion based on the VITS model:

```text
`#python

def generate_audio(text):
  # Generate speech from the input text using the Narrator (VITS model)
  Narrated_Text = Narrator(text)

  # Extract the audio data and sampling rate
  audio_data = np.array(Narrated_Text\["audio"\][0])
  sampling_rate = Narrated_Text["sampling_rate"]

  # Save the generated speech as a WAV file
  wavfile.write("generated_audio.wav", rate=sampling_rate, data=audio_data)

  # Return the filename of the saved audio file
  return "generated_audio.wav"
`
```

That’s
 great, but we need to make sure there’s a bridge that connects the text
 that the app generates from an image to the speech conversion. We can
write a function that uses BLIP to generate the text and then calls the `generate_audio()` function we just defined:

```text
`#python
def caption_my_image(pil_image):
  # Use BLIP to generate a text description of the input image
  semantics = caption_image(images=pil_image)\[0\]["generated_text"]

  # Generate audio from the text description
  return generate_audio(semantics)
`
```

### Building The User Interface [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#building-the-user-interface)

Our
 app would be pretty useless if there was no way to interact with it.
This is where Gradio comes in. We will use it to create a form that
accepts an image file as an input and then outputs the generated text
for display as well as the corresponding file containing the speech.

```text
`#python

main_tab = gr.Interface(
  fn=caption_my_image,
  inputs=[gr.Image(label="Select Image", type="pil")],
  outputs=[gr.Audio(label="Generated Audio")],
  title=" Image Audio Description App",
  description="This application provides audio descriptions for images."
)

# Information tab
info_tab = gr.Markdown("""
  # Image Audio Description App
  ### Purpose
  This application is designed to assist visually impaired users by providing audio descriptions of images. It can also be used in various scenarios such as creating audio captions for educational materials, enhancing accessibility for digital content, and more.

  ### Limits
  - The quality of the description depends on the image clarity and content.
  - The application might not work well with images that have complex scenes or unclear subjects.
  - Audio generation time may vary depending on the input image size and content.
  ### Note
  - Ensure the uploaded image is clear and well-defined for the best results.
  - This app is a prototype and may have limitations in real-world applications.
""")

# Combine both tabs into a single app
 demo = gr.TabbedInterface(
  [main_tab, info_tab],
  tab_names=["Main", "Information"]
)

demo.launch()
`
```

The
 interface is quite plain and simple, but that’s OK since our work is
purely for demonstration purposes. You can always add to this for your
own needs. The important thing is that you now have a working
application you can interact with.

At this point, you could run
the app and try it in Google Collab. You also have the option to deploy
your app, though you’ll need hosting for it. [Hugging Face also has a feature called Spaces](https://huggingface.co/spaces/launch) that you can use to deploy your work and run it without Google Collab. There’s even a [guide](https://huggingface.co/blog/gradio-spaces#uploading-your-models-to-the-spaces) you can use to set up your own Space.

Here’s the final app that you can try by uploading your own photo:

# Image Audio Captioning App

This application provides audio descriptions for images..

 Select Image

Drop Image Here - or - Click to Upload

 Generated Audio

## Coming Up… [#](https://www.smashingmagazine.com/2024/07/integrating-image-to-text-and-text-to-speech-models-part1/#coming-up)

We
 covered a lot of ground in this tutorial! In addition to learning about
 VLMs and TTS models at a high level, we looked at different examples of
 them and then covered how to find and compare models.

But the
rubber really met the road when we started work on our app. Together, we
 made a useful tool that generates text from an image file and then
sends that text to a TTS model to convert it into speech that is
announced out loud and downloadable as either an MP3 or WAV file.

But we’re not done just yet! What if we could glean even more detailed information from images and our **app not only describes the images but can also carry on a conversation about them**?

Sounds exciting, right? This is exactly what we’ll do in the second part of this tutorial.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
