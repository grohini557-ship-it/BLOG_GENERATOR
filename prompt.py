from langchain_core.prompts import PromptTemplate

blog_prompt = PromptTemplate(
    input_variables=["topic","tone","length","audience"],
    template="""
    You are an expert content writer.
    Write a {length} blog post.

    Topic: {topic}
    Tone:{tone}
    Audience:{audience}

    Include:
    -Catchy Title
    -Introdution
    -4-5 headings
    -Pratical examples
    -Conclusion
    -Key takeaways

    Return the response in Markdown
    """
    
)