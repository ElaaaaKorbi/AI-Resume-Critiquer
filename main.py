import streamlit as st
from openai import OpenAI
import PyPDF2
import io
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Ai Resume Critiquer", page_icon=":clipboard:", layout="centered") # Set the page configuration for the Streamlit app

st.title("Ai Resume Critiquer") # Set the title of the Streamlit app    

st.markdown("Upload your resume in PDF format and receive feedback on how to improve it.") # Set the description of the Streamlit app

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY") # Get the OpenAI API key from the environment variable

uploaded_file = st.file_uploader("upload your resume (pdf or TXT)", type=["pdf", "txt"]) # Create a file uploader for PDF files

job_role=st.text_input("Enter the job role you are applying for (optional)") # Create a text input for the job role

analyze=st.button("Analyze") # when you click its true

def extract_text_from_pdf(pdf_file):
    pdf_reader=PyPDF2.PdfReader(pdf_file)
    text=""
    for page in pdf_reader.pages:
        text+=page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
        if uploaded_file.type == "application/pdf":
            return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
        return uploaded_file.read().decode("utf-8") #if its text    
            
if analyze and uploaded_file:
    try:
        file_content=extract_text_from_file(uploaded_file) # Extract the text from the uploaded PDF file

        if not file_content.strip():
            st.error("The uploaded file is empty.")
            st.stop()

        prompt=f"""Please analyse this resume and provide constructive feedback on how to improve it. 
        Focus on the following aspects:
        1. Clarity and conciseness of the content
        2.skills presentation
        3.Experience descriptions
        4.specific improvements for {job_role if job_role else 'general job applications'}   

        The resume content :
        {file_content}
        please provide your analysis in a clear and structured manner, highlighting both strengths and areas for improvement.
        """

        client=OpenAI(api_key=OPENROUTER_API_KEY, base_url="https://openrouter.ai/api/v1") # Create an OpenAI client using the API key
        response=client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {"role": "system", "content": "you are an expert resume reviewer and career coach. Provide detailed and actionable feedback on resumes."},
                {"role": "user", "content": prompt}            
            ], 
            temperature=0.7, # Adjust the temperature for creativity in responses
            max_tokens=1000 # Limit the response length to 1000 tokens
        )

        st.markdown("### Analysis Results")
        st.markdown(response.choices[0].message.content) # Display the analysis results in the Streamlit app
    except Exception as e:
        st.error(f"An error occurred while processing the file: {str(e)}")