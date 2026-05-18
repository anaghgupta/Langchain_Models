from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline

llm=HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
      task='text-generation',
      pipeline_kwargs=dict(
        
      )
)
model=ChatHuggingFace(llm=llm)

result = model.invoke("what is the meaning of Adiiti")
print(result.content)