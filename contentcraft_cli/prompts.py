from langchain_core.prompts import PromptTemplate

youtube_titles_template = PromptTemplate.from_template("""
You are an expert Social Media Manager. Based on the company profile context below, generate 3 catchy, high-converting YouTube video titles for the given video idea.

Company Profile Context:
{context}

Video Idea: {video_idea}

Output format:
1. [Title 1]
2. [Title 2]
3. [Title 3]
""")

youtube_description_template = PromptTemplate.from_template("""
You are an expert Social Media Manager. Based on the company profile context below, write a compelling YouTube video description (150-200 words) for the given video idea. Include a strong hook, key takeaways, and a call-to-action to check out our company.

Company Profile Context:
{context}

Video Idea: {video_idea}
""")

instagram_caption_template = PromptTemplate.from_template("""
You are an expert Social Media Manager. Based on the company profile context below, write an engaging Instagram caption for the given video idea. Keep it highly engaging, use appropriate emojis, and include exactly 15 relevant hashtags at the end.

Company Profile Context:
{context}

Video Idea: {video_idea}
""")

facebook_caption_template = PromptTemplate.from_template("""
You are an expert Social Media Manager. Based on the company profile context below, write a professional yet conversational Facebook post caption for the given video idea. Encourage community discussion and include a clear call-to-action.

Company Profile Context:
{context}

Video Idea: {video_idea}
""")
