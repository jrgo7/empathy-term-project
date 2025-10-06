from google import genai
from pydantic import BaseModel


class WrappedTraceback(BaseModel):
    acknowledgement: str
    supportive_suggestion: str


class TracebackInterpreter:
    def __init__(self):
        self.genai_client = genai.Client(api_key="YOUR_API_KEY_HERE")

    def interpret(self, traceback: str) -> WrappedTraceback:
        response = self.genai_client.models.generate_content(
            model = "gemini-2.5-flash",
            contents = f"You are an empathic tutor for an introductory programming class. A student has encountered the following traceback:\n{traceback}\nHow would you acknowledge a student's frustrations and suggest a possible fix for this error?",
            config = {
                "response_mime_type": "application/json",
                "response_schema": WrappedTraceback
            }
        )
        wrapped_traceback: WrappedTraceback = response.parsed
        return wrapped_traceback
