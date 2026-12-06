# A High-Level Overview Of Large Language Model Concepts, Use Cases, And Tools

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-10-11T23:55:00.000-07:00
- **Last updated:** 2023-11-04T02:26:58.837-07:00
- **Labels:** AI, Apps, Tools
- **Original article:** [https://honeyvig.blogspot.com/2023/10/a-high-level-overview-of-large-language.html](https://honeyvig.blogspot.com/2023/10/a-high-level-overview-of-large-language.html)
- **Blogger post ID:** `1598547990928225138`

---

While
 AI remains a collective point of interest — or doom, depending on your
outlook — it also remains a bit of a black box. What exactly is inside
an AI application that makes it seem as though it can hold a
conversation? Discuss the concept of large language models (LLMs) and
how they are implemented with a set of data to develop an application.
Joas compares a collection of no-code and low-code apps designed to help
 you get a feel for not only how the concept works but also to get a
sense of what types of models are available to train AI on different
skill sets.

Even though a simple online search turns
up countless tutorials on using Artificial Intelligence (AI) for
everything from generative art to making technical documentation easier
to use, there’s still plenty of mystery around it. What goes inside an
AI-powered tool like ChatGPT? How does Notion’s AI feature know how to
summarize an article for me on the fly? Or how are a bunch of sites
suddenly popping up that can aggregate news and auto-publish a slew of
“new” articles from it?

It all can seem like a black box of
mysterious, arcane technology that requires an advanced computer science
 degree to understand. What I want to show you, though, is how we can
peek inside that box and see how everything is wired up.

Specifically, this article is about **large language models (LLMs)**
 and how they “imbue” AI-powered tools with intelligence for answering
queries in diverse contexts. I have previously written tutorials on how
to use an LLM to [transcribe and evaluate the expressed sentiment of audio files](https://www.smashingmagazine.com/2023/09/generating-real-time-audio-sentiment-analysis-ai/).
 But I want to take a step back and look at another way around it that
better demonstrates — and visualizes — how data flows through an
AI-powered tool.

We will discuss LLM use cases, look at several
new tools that abstract the process of modeling AI with LLM with visual
workflows, and get our hands on one of them to see how it all works.

## Large Language Models Overview [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#large-language-models-overview)

Forgoing
 technical terms, LLMs are vast sets of text data. When we integrate an
LLM into an AI system, we enable the system to leverage the language
knowledge and capabilities developed by the LLM through its own
training. You might think of it as dumping a lifetime of knowledge into
an empty brain, assigning that brain to a job, and putting it to work.

“Knowledge”
 is a convoluted term as it can be subjective and qualitative. We
sometimes describe people as “book smart” or “street smart,” and they
are both types of knowledge that are useful in different contexts. This
is what artificial “intelligence” is created upon. AI is fed with data,
and that is what it uses to frame its understanding of the world,
whether it is text data for “speaking” back to us or visual data for
generating “art” on demand.

### Use Cases [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#use-cases)

As
 you may imagine (or have already experienced), the use cases of LLMs in
 AI are many and along a wide spectrum. And we’re only in the early days
 of figuring out what to make with LLMs and how to use them in our work.
 A few of the most common use cases include the following.

- **Chatbot**
[LLMs play a crucial role in building chatbots](https://www.wired.com/story/how-chatgpt-works-large-language-model/)
 for customer support, troubleshooting, and interactions, thereby
ensuring smooth communications with users and delivering valuable
assistance. [Salesforce is a good example](https://www.salesforce.com/products/customer-service-chatbot/) of a company offering this sort of service.

- **Sentiment Analysis**
[LLMs can analyze text for emotions.](https://www.smashingmagazine.com/2023/06/ai-detect-sentiment-audio-files/) Organizations use this to collect data, summarize feedback, and quickly identify areas for improvement. [Grammarly’s “tone detector” is one such example](https://www.grammarly.com/tone), where AI is used to evaluate sentiment conveyed in content.

- **Content Moderation**
Content
 moderation is an important aspect of social media platforms, and LLMs
come in handy. They can spot and remove offensive content, including
hate speech, harassment, or inappropriate photos and videos, which is
exactly what [Hubspot’s AI-powered content moderation feature](https://blog.hubspot.com/marketing/ai-content-moderation) does.

- **Translation**
Thanks
 to impressive advancements in language models, translation has become
highly accurate. One noteworthy example is Meta AI’s latest model, [SeamlessM4T](https://ai.meta.com/blog/seamless-m4t/?utm_source=twitter&utm_medium=organic_social&utm_campaign=seamless&utm_content=video), which represents a big step forward in speech-to-speech and speech-to-text technology.

- **Email Filters**
LLMs
 can be used to automatically detect and block unwanted spam messages,
keeping your inbox clean. When trained on large datasets of known spam
emails, the models learn to identify suspicious links, phrases, and
sender details. This allows them to distinguish legitimate messages from
 those trying to scam users or market illegal or fraudulent goods and
services. Google has offered [AI-based spam protection](https://www.theverge.com/2019/2/6/18213453/gmail-tensorflow-machine-learning-spam-100-million) since 2019.

- **Writing Assistance**
Grammarly
 is the ultimate example of an AI-powered service that uses LLM to
“learn” how you write in order to make writing suggestions. But this
extends to other services as well, including [Gmail’s “Smart Reply” feature](https://blog.google/products/gmail/save-time-with-smart-reply-in-gmail/). The same thing is true of Notion’s AI feature, which is capable of [summarizing a page of content or meeting notes](https://www.notion.so/help/guides/notion-ai-for-docs). Hemmingway’s app recently shipped a [beta AI integration that corrects writing on the spot](https://4.hemingwayapp.com/beta).

- **Code and Development**
This is the one that has many developers worried about AI coming after their jobs. It hit the commercial mainstream with [GitHub Copilot](https://github.com/features/copilot), a service that performs automatic code completion. Same with [Amazon’s CodeWhisperer](https://aws.amazon.com/codewhisperer/). Then again, AI can be used to help sharpen development skills, which is the case of [MDN’s AI Help feature](https://developer.mozilla.org/en-US/blog/introducing-ai-help/).

Again,
 these are still the early days of LLM. We’re already beginning to see
language models integrated into our lives, whether it’s in our writing,
email, or customer service, among many other services that seem to pop
up every week. This is an evolving space.

Meet **[Touch Design for Mobile Interfaces](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)**, Steven Hoober’s brand-new guide on **designing for mobile** with proven, universal, human-centric guidelines. **400 pages**, jam-packed with in-depth user research and **best practices**.

[Jump to table of contents ↬](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

[![Feature Panel](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/b14658fc-bb2d-41a6-8d1a-70eaaf1b8ec8/touch-design-book-shop-opt.png)](https://www.smashingmagazine.com/printed-books/touch-design-for-mobile-interfaces/)

## Types Of Models [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#types-of-models)

There are all kinds of AI models tailored for different applications. You can scroll through [Sapling’s large list](https://sapling.ai/llm/index)
 of the most prominent commercial and open-source LLMs to get an idea of
 all the diverse models that are available and what they are used for.
Each model is the context in which AI views the world.

Let’s look at some real-world examples of how LLMs are used for different use cases.

**Natural Conversation**
Chatbots need to master the art of conversation. Models like [Anthropic’s Claude](https://www.anthropic.com/index/claude-2)
 are trained on massive collections of conversational data to chat
naturally on any topic. As a developer, you can tap into Claude’s
conversational skills through an API to create interactive assistants.

**Emotions**
Developers can leverage powerful pre-trained models like [Falcon](https://falconllm.tii.ae/)
 for sentiment analysis. By fine-tuning Falcon on datasets with
emotional labels, it can learn to accurately detect the sentiment in any
 text provided.

**Translation**
Meta AI released [SeamlessM4T](https://ai.meta.com/blog/seamless-m4t/?utm_source=twitter&utm_medium=organic_social&utm_campaign=seamless&utm_content=video),
 an LLM trained on huge translated speech and text datasets. This
multilingual model is groundbreaking because it translates speech from
one language into another without an intermediary step between input and
 output. In other words, SeamlessM4T enables real-time voice
conversations across languages.

**Content Moderation**
As a developer, you can integrate powerful moderation capabilities using [OpenAI’s API](https://platform.openai.com/docs/guides/moderation/overview), which includes a LLM trained thoroughly on flagging toxic content for the purpose of community moderation.

**Spam Filtering**
Some LLMs are [used to develop AI programs capable of text classification tasks](https://huggingface.co/models?pipeline_tag=text-classification&sort=trending),
 such as spotting spam emails. As an email user, the simple act of
flagging certain messages as spam further informs AI about what
constitutes an unwanted email. After seeing plenty of examples, AI is
capable of establishing patterns that allow it to block spam before it
hits the inbox.

## Not All Language Models Are Large [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#not-all-language-models-are-large)

While
 we’re on the topic, it’s worth mentioning that not all language models
are “large.” There are plenty of models with smaller sets of data that
may not go as deep as ChatGPT 4 or 5 but are well-suited for personal or
 niche applications.

For example, check out [the chat feature that Luke Wrobleski added to his site](https://ask.lukew.com/chat). He’s using a smaller language model, so the app at least knows how to form sentences, but is primarily trained on [Luke’s archive of blog posts](https://www.lukew.com/ff/).
 Typing a prompt into the chat returns responses that read very much
like Luke’s writings. Better yet, Luke’s virtual persona will admit when
 a topic is outside of the scope of its knowledge. An LLM would provide
the assistant with too much general information and would likely try to
answer any question, regardless of scope. Members from the University of
 Edinburgh and the Allen Institute for AI published a paper in January
2023 ([PDF](https://arxiv.org/pdf/2301.12726.pdf)) that advocates the use of *specialized* language models for the purpose of more narrowly targeted tasks.

## Low-Code Tools For LLM Development [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#low-code-tools-for-llm-development)

So
 far, we’ve covered what an LLM is, common examples of how it can be
used, and how different models influence the AI tools that integrate
them. Let’s discuss that last bit about integration.

Many
technologies require a steep learning curve. That’s especially true with
 emerging tools that might be introducing you to new technical concepts,
 as I would argue is the case with AI in general. While AI is not a new
term and has been studied and developed over decades in various forms,
its entrance to the mainstream is certainly new and sparks the recent
buzz about it. There’s been plenty of recent buzz in the front-end
development community, and many of us are scrambling to wrap our minds
around it.

Thankfully, new resources can help abstract all of this
 for us. They can power an AI project you might be working on, but more
importantly, they are useful for learning the concepts of LLM by
removing advanced technical barriers. You might think of them as “low”
and “no” code tools, like [WordPress.com vs. self-hosted WordPress](https://wordpress.com/go/website-building/the-new-wordpress-way-modern-and-no-code/) or a visual [React editor](https://www.smashingmagazine.com/2023/06/codux-react-visual-editor-improves-developer-experience/) that is integrated with your IDE.

Low-code
 platforms make it easier to leverage large language models without
needing to handle all the coding and infrastructure yourself. Here are
some top options:

### Chainlit [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#chainlit)

[Chainlit](https://docs.chainlit.io/overview) is an open-source Python package that is capable of building a ChatGPT-style interface using a visual editor.

Source: [GitHub](https://github.com/Chainlit/chainlit).

Features:

- **Visualize logic**: See the step-by-step reasoning behind outputs.

- **Integrations**: Chainlit supports other tools like LangChain, [LlamaIndex](https://gpt-index.readthedocs.io/en/stable/), and [Haystack](https://haystack.deepset.ai/).

- **Cloud deployment**: Push your app directly into a production environment.

- **Collaborate with your team**: Annotate dataset and run team experiments.

And since it’s open source, Chainlit is freely available at no cost.

### LLMStack [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#llmstack)

[![LLMStack visual editing interface](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-llm.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-llm.png)Source: [LLMStack](https://llmstack.ai/docs/getting-started/ui). ([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-llm.png))

[LLMStack](https://llmstack.ai/)
 is another low-code platform for building AI apps and chatbots by
leveraging large language models. Multiple models can be chained
together into “pipelines” for channeling data. LLMStack supports
standalone app development but also provides hosting that can be used to
 [integrate an app into sites and products via API](https://llmstack.ai/docs/apps/sharing) or connected to platforms like Slack or Discord.

LLMStack is also what powers [Promptly](https://trypromptly.com), a cloud version of the app with freemium subscription pricing that includes a free tier.

### FlowiseAI [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#flowiseai)

Source: [FlowiseAI](https://flowiseai.com/)

What makes [Flowise](https://flowiseai.com)[AI](https://flowiseai.com)
 unique is its drag-and-drop interface. It’s a lot like working with a
mind-mapping app or a flowchart that stitches apps together with LLM
APIs for a truly no-code visual editing experience. Plus, Flowise is
freely available as an [open-source project](https://github.com/FlowiseAI/Flowise). You can grab any of the [330K-plus LLMs in the Hugging Face community](https://huggingface.co/models).

Cloud
 hosting is a feature that is on the horizon, but for now, it is
possible to self-host FlowiseAI apps or deploy them on other services
such as [Raleway](https://railway.app/template/pn4G8S?referralCode=WVNPD9), [Render](https://docs.flowiseai.com/deployment/render), and [Hugging Face Spaces](https://docs.flowiseai.com/deployment/hugging-face).

### Stack AI [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#stack-ai)

[![Stack AI visual editing interface](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-ai-screenshot.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-ai-screenshot.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/stack-ai-screenshot.png))

[Stack AI](https://www.stack-ai.com)
 is another no-code offering for developing AI apps integrated with
LLMs. It is much like FlowiseAI, particularly the drag-and-drop
interface that visualizes connections between apps and APIs. One thing I
 particularly like about Stack AI is how it incorporates “data loaders”
to fetch data from other platforms, like Slack or a Notion database.

I also like that Stack AI provides a wider range of LLM offerings. That said, [it will cost you](https://huggingface.co/models).
 While Stack AI offers a free pricing tier, it is restricted to a single
 project with only 100 runs per month. Bumping up to the first paid tier
 will set you back $199 per month, which I suppose is used toward the
costs of accessing a wider range of LLM sources. For example, Flowise AI
 works with any LLM in the Hugging Face community. So does Stack AI, but
 it also gives you access to commercial LLM offerings, like Anthropic’s [Claude models](https://www.anthropic.com/product) and Google’s [PaLM](https://developers.generativeai.google), as well as additional open-source offerings from [Replicate](https://replicate.com).

### Voiceflow [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#voiceflow)

Source: [Voiceflow](https://www.voiceflow.com/)

[Voiceflow](https://www.voiceflow.com)
 is like Flowise and Stack AI in the sense that it is another no-code
visual editor. The difference is that Voiceflow is a niche offering **focused solely on developing voice assistant and chat applications**.
 Whereas the other offerings could be used to, say, train your Gmail
account for spam filtering, Voiceflow is squarely dedicated to
developing voice flows.

There is a free [sandbox](https://www.voiceflow.com/pricing) you can use to test Voiceflow’s features, but using Voiceflow for production-ready app development [starts at $50 per month](https://www.voiceflow.com/pricing) for individual use and $185 per month for collaborative teamwork for up to three users.

### “The Rest” [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#the-rest)

The
 truth is that no-code and low-code visual editors for developing
AI-powered apps with integrated LLMs are being released all the time, or
 so it seems. Profiling each and every one is outside the scope of this
article, though it would certainly be useful perhaps in another article.

That
 said, I have compiled a list of seven other tools in the following
table. Even though I have not taken the chance to demo each and every
one of them, I am providing what information I know about them from
their sites and documentation, so you have a wider set of tools to
compare and evaluate for your own needs.

NameDescriptionExample UsesPricingDocumentation

[Dify](https://dify.ai/)“Seamlessly build & manage AI-native apps based on GPT-4.”Chatbots, natural language search, content generation, summarization, sentiment analysis.Free (open source)[Documentation](https://docs.dify.ai/getting-started/readme)

[re:tune](https://retune.so/)“Build chatbots for any use case, from customer support to sales and more.”
“Connect any data source to your chatbot, from your website to hyper-personalized customer data."Customer service chatbots, sales assistants.[$0-$399 per month](https://retune.so/pricing) with lifetime access plans available.[Roadmap](https://retune.so/roadmap)

[Botpress](https://botpress.com/)“The
 first next-generation chatbot builder powered by OpenAI. Build
ChatGPT-like bots for your project or business to get things done.”Chatbots, natural language search, content generation, summarization, sentiment analysis.[Free for up to 1,000 runs per month](https://botpress.com/pricing) with monthly pricing for additional runs in $25 increments.[Documentation](https://botpress.com/pricing)

[Respell](https://www.respell.ai/)“Respell
 makes it easy to use AI in your work life. Our drag-and-drop workflow
builder can automate a tedious process in minutes. Powered by the latest
 AI models.”Chatbots, natural language search, content generation, summarization, sentiment analysis.[A free starter plan is available](https://www.respell.ai/pricing) with more features and integrations starting at $20 per month.[Documentation](https://docs.respell.ai/overview)

[Superagent](https://www.superagent.sh/)"Make
 your applications smarter and more capable with AI-driven agents. Build
 unique ChatGPT-like experiences with custom knowledge, brand identity,
and external APIs.”Chatbots, legal document analysis, educational content generation, code reviews.Free (open source)[Documentation](https://docs.superagent.sh/)

[Shuttle](https://www.shuttle.rs/ai?ref=theresanaiforthat)“ShuttleAI
 is comprised of multiple LLM agents working together to handle your
request. Starting from the beginning itself, they expand upon the user’s
 prompt, reason about the project, and define a plan of action.”Creating
 a social media or community platform; developing an e-commerce
site/store; making a booking/reservation system; constructing a
dashboard for data insights.Free with [custom pricing options](https://www.shuttle.rs/pricing) while Shuttle Pro is in a beta trial.[Documentation](https://docs.shuttle.rs/introduction/welcome)

[Passio](https://www.passio.ai/?ref=theresanaiforthat)“Ready
 to use Mobile AI Modules and SDK for your brand. Our Mobile AI platform
 supports complete end-to-end development of AI-powered applications,
enabling you to rapidly add computer vision and AI-powered experiences
to your apps.”Food nutrition analysis, paint color detection, object identification.Free[Blog](https://www.passio.ai/blog)

-
          [![Article image](https://files.smashing.media/partners/progress/kendoui-angular.svg)

It has never been more accessible to have a Data Grid ready in a day.

            Try Our Grid](https://bit.ly/kendo_ui_angular)

## Example: AI Career Assistant With FlowiseAI [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#example-ai-career-assistant-with-flowiseai)

Let’s
 get a feel for developing AI applications with no-code tools. In this
section, I will walk you through a demonstration that uses FlowiseAI to
train an AI-powered career assistant app trained with LLMs. The idea is
less about promoting no-code tools than it is an extremely convenient
way to visualize how the components of an AI application are wired
together and where LLMs fit in.

Why are we using FlowiseAI instead
 of any other no-code and low-code tools we discussed? I chose it
primarily because I found it to be the easiest one to demo without
additional pricing and configurations. FlowiseAI may very well be the
right choice for your project, but please carefully evaluate and
consider other options that may be more effective for your specific
project or pricing constraints.

I also chose FlowiseAI because it leverages [LangChain](https://github.com/langchain-ai/langchainjs),
 an open-source framework for building applications using large language
 models. LangChain provides components like prompt templates, LLMs, and
memory that can be chained together to develop use cases like chatbots
and question-answering.

To see the possibilities of FlowiseAI
first-hand, we’ll use it to develop an AI assistant that offers
personalized career advice and guidance by exploring a user’s interests,
 skills, and career goals. It will take all of these inputs and return a
 list of cities that not only have a high concentration of jobs that fit
 the user’s criteria but that provide a good “quality of life” as well.

These are the components we will use to piece together the experience:

- [Retrievers](https://js.langchain.com/docs/modules/data_connection/retrievers/) (i.e., interfaces that return documents given an unstructured query);

- [Chains](https://js.langchain.com/docs/modules/chains/) (i.e., the ability to compose components by linking them together visually);

- [Language models](https://js.langchain.com/docs/modules/chains/foundational/llm_chain) (i.e., what “trains” the assistant);

- [Memory](https://js.langchain.com/docs/modules/memory/) (i.e., storing previous sessions);

- [Tools](https://js.langchain.com/docs/modules/agents/tools/) (i.e., functions);

- [Conversational agent](https://js.langchain.com/docs/modules/agents/agent_types/chat_conversation_agent) (i.e., determine which tools to use based on the user’s input).

These
 are the foundational elements that pave the way for creating an
intelligent and efficient assistant. Here is a visual of the final
configuration in Flowise:

[![A visual of the final configuration in Flowise, showing how the workflow is organized](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-full-workflow.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-full-workflow.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-full-workflow.png))
## Install FlowiseAI [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#install-flowiseai)

First
 things first, we need to get FlowiseAI up and running. FlowiseAI is an
open-source application that can be installed from the command line.

You can install it with the following command:

```text
`npm install -g flowise
`
```

Once installed, start up Flowise with this command:

```text
`npx flowise start
`
```

From here, you can access FlowiseAI in your browser at `localhost:3000`.

[![FlowiseAI initial screen designed to display chat flows](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-start-screen.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-start-screen.png)This is the screen you should see after FlowwiseAI is successfully installed. ([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-start-screen.png))

It’s possible to serve FlowiseAI so that you can access it online and provide access to others, which is [well-covered in the documentation](https://docs.flowiseai.com/deployment).

### Setting Up Retrievers [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#setting-up-retrievers)

**Retrievers** are templates that the multi-prompt chain will query.

Different retrievers provide different templates that query different things. In this case, we want to select the [**Prompt Retriever**](https://github.com/FlowiseAI/Flowise/tree/main/packages/components/nodes/retrievers)
 because it is designed to retrieve documents like PDF, TXT, and CSV
files. Unlike other types of retrievers, the Prompt Retriever does not
actually need to *store* those documents; it only needs to fetch them.

Let’s
 take the first step toward creating our career assistant by adding a
Prompt Retriever to the FlowiseAI canvas. The “canvas” is the visual
editing interface we’re using to cobble the app’s components together
and see how everything connects.

Adding the Prompt Retriever requires us to first navigate to the **Chatflow**
 screen, which is actually the initial page when first accessing
FlowiseAI following installation. Click the “Add New” button located in
the top-right corner of the page. This opens up the canvas, which is
initially empty.

[![Empty canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-chatflow-canvas.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-chatflow-canvas.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-chatflow-canvas.png))

The “Plus” (+) button is what we want to click to open up the library of items we can add to the canvas. Expand the **Retrievers** tab, then drag and drop the **Prompt Retriever** to the canvas.

[![Retrievers tab](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever.png))

The Prompt Retriever takes three inputs:

- **Name**: The name of the stored prompt;

- **Description**: A brief description of the prompt (i.e., its purpose);

- **Prompt system message**: The initial prompt message that provides context and instructions to the system.

Our career assistant will provide **career suggestions**, **tool recommendations**, **salary information**, and **cities with matching jobs**.
 We can start by configuring the Prompt Retriever for career
suggestions. Here is placeholder content you can use if you are
following along:

- **Name**: Career Suggestion;

- **Description**: Suggests careers based on skills and experience;

- **Prompt system message**:
 You are a career advisor who helps users identify a career direction
and upskilling opportunities. Be clear and concise in your
recommendations.

[![Configuring the Prompt Retriever with inputs](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever-add.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever-add.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retriever-add.png))

Be sure to repeat this step three more times to create each of the following:

- Tool recommendations,

- Salary information,

- Locations.

[![Four configured prompt retrievers on the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retrievers-all.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retrievers-all.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-prompt-retrievers-all.png))
### Adding A Multi-Prompt Chain [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#adding-a-multi-prompt-chain)

A **Multi-Prompt Chain**
 is a class that consists of two or more prompts that are connected
together to establish a conversation-like interaction between the user
and the career assistant.

The idea is that we combine the
 four prompts we’ve already added to the canvas and connect them to the
proper tools (i.e., chat models) so that the career assistant can prompt
 the user for information and collect that information in order to
process it and return the generated career advice. It’s sort of like a
normal system prompt but with a conversational interaction.

The **Multi-Prompt Chain** node can be found in the “Chains” section of the same inserter we used to place the Prompt Retriever on the canvas.

[![Inserting the multi-prompt chain to the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt.png))

Once
 the Multi-Prompt Chain node is added to the canvas, connect it to the
prompt retrievers. This enables the chain to receive user responses and
employ the most appropriate language model to generate responses.

To
 connect, click the tiny dot next to the “Prompt Retriever” label on the
 Multi-Prompt Chain and drag it to the “Prompt Retriever” dot on each
Prompt Retriever to draw a line between the chain and each prompt
retriever.

[![The chain connected to each prompt retreiver](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt-add.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt-add.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-multi-chain-prompt-add.png))
### Integrating Chat Models [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#integrating-chat-models)

This is where we start interacting with LLMs. In this case, we will integrate Anthropic’s [Claude chat model](https://www.anthropic.com/product).
 Claude is a powerful LLM designed for tasks related to complex
reasoning, creativity, thoughtful dialogue, coding, and detailed content
 creation. You can get a feel for Claude by [registering for access](https://claude.ai/login) to interact with it, similar to how you’ve played around with OpenAI’s ChatGPT.

From the inserter, open “Chat Models” and drag the **ChatAnthropic** option onto the canvas.

[![Inserting the ChatAnthropic node to the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude.png))

Once
 the ChatAnthropic chat model has been added to the canvas, connect its
node to the Multi-Prompt Chain’s “Language Model” node to establish a
connection.

[![Connecting the language model to the mutlti-chain prompt](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-add.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-add.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-add.png))

It’s worth noting at this point that Claude requires an API key in order to access it. [Sign up for an API key on the Anthropic website](https://console.anthropic.com/login) to create a new API key. Once you have an API key, provide it to the Mutli-Prompt Chain in the “Connect Credential” field.

[![Anthropic API field with the credential name and API key](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-api.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-api.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-anthropic-claude-api.png))
### Adding A Conversational Agent [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#adding-a-conversational-agent)

The **Agent** component in FlowiseAI allows our assistant to do more tasks, like accessing the internet and sending emails.

It connects external services and APIs, making the assistant more versatile. For this project, we will use a **Conversational Agent**, which can be found in the inserter under “Agent” components.

[![Adding the Conversational Agent to the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent.png))

Once
 the Conversational Agent has been added to the canvas, connect it to
the Chat Model to “train” the model on how to respond to user queries.

[![Conversational Agent connected to the Chat Model](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent-add.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent-add.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-conversational-agent-add.png))
### Integrating Web Search Capabilities [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#integrating-web-search-capabilities)

The
 Conversational Agent requires additional tools and memory. For example,
 we want to enable the assistant to perform Google searches to obtain
information it can use to generate career advice. The **Serp API** node can do that for us and is located under “Tools” in the inserter.

[![Adding the Serp API node to the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi.png))

Like Claude, Serp API requires an API key to be added to the node. [Register with the Serp API site](https://serpapi.com/) to create an API key. Once the API is configured, connect Serp API to the Conversational Agent’s “Allowed Tools” node.

[![Connecting Serp API to the Conversational Agent](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi-add.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi-add.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-serpapi-add.png))
### Building In Memory [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#building-in-memory)

The **Memory** component enables the career assistant to retain conversation information.

This way, the app remembers the conversation and can reference it during the interaction or even to inform future interactions.

There
 are different types of memory, of course. Several of the options in
FlowiseAI require additional configurations, so for the sake of
simplicity, we are going to add the **Buffer Memory** node
to the canvas. It is the most general type of memory provided by
LangChain, taking the raw input of the past conversation and storing it
in a history parameter for reference.

Buffer Memory connects to the Conversational Agent’s “Memory” node.

[![ Connecting Buffer Memory to the Conversational Agent](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-buffer-memory.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-buffer-memory.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-buffer-memory.png))

[https://www.smashingmagazine.com/contact/](https://www.smashingmagazine.com/contact/)

## The Final Workflow [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#the-final-workflow)

At this point, our workflow looks something like this:

- Four **prompt retrievers** that provide the prompt templates for the app to converse with the user.

- A **multi-prompt chain**
 connected to each of the four prompt retrievers that chooses the
appropriate tools and language models based on the user interaction.

- The **Claude language model** connected to the multi-chain prompt to “train” the app.

- A **conversational agent** connected to the Claude language model to allow the app to perform additional tasks, such as Google web searches.

- **Serp API** connected to the conversational agent to perform bespoke web searches.

- **Buffer memory** connected to the conversational agent to store, i.e., “remember,” conversations.

[![Showing the entire workfloe on the canvas](https://res.cloudinary.com/indysigner/image/fetch/f_auto,q_80/w_400/https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-final-workflow.png)](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-final-workflow.png)([Large preview](https://files.smashing.media/articles/overview-large-language-model-concepts-use-cases-tools/flowiseai-final-workflow.png))

If you haven’t done so already, this is a great time to save the project and give it a name like “Career Assistant.”

### Final Demo

Watch
 the following video for a quick demonstration of the final workflow we
created together in FlowiseAI. The prompts lag a little bit, but you
should get the idea of how all of the components we connected are
working together to provide responses.

## Conclusion

As
 we wrap up this article, I hope that you’re more familiar with the
concepts, use cases, and tools of large language models. LLMs are a key
component of AI because they are the “brains” of the application, **providing the lens through which the app understands how to interact with and respond to human input**.

We
 looked at a wide variety of use cases for LLMs in an AI context, from
chatbots and language translations to writing assistance and summarizing
 large blocks of text. Then, we demonstrated how LLMs fit into an AI
application by using FlowiseAI to create a visual workflow. That
workflow not only provided a visual of how an LLM, like Claude, informs a
 conversation but also how it relies on additional tools, such as APIs,
for performing tasks as well as memory for storing conversations.

The
 career assistant tool we developed together in FlowiseAI was a detailed
 visual look inside the black box of AI, providing us with a map of the
components that feed the app and how they all work together.

Now
that you know the role that LLMs play in AI, what sort of models would
you use? Is there a particular app idea you have where a specific
language model would be used to train it?

### References [#](https://www.smashingmagazine.com/2023/10/overview-large-language-model-concepts-use-cases-tools/#references)

- “[Generating Real-Time Audio Sentiment Analysis With AI](https://www.smashingmagazine.com/2023/09/generating-real-time-audio-sentiment-analysis-ai/),” (Smashing Magazine)

- [LangChain documentation](https://js.langchain.com/docs/get_started/introduction)

- [FlowiseAI documentation](https://docs.flowiseai.com)

- [Hugging Face models directory](https://huggingface.co/models)

- [Anthropic’s Claude language model](https://www.anthropic.com/product)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
