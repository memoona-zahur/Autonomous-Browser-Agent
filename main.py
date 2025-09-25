from browser_use.llm import ChatOpenAI
from browser_use import Agent, BrowserSession
from dotenv import load_dotenv
load_dotenv()

import asyncio
from fastapi import FastAPI, Form

llm = ChatOpenAI(model="gpt-4.1-2025-04-14")


async def browser_agent(title, first_name, last_name, email):
    # Define Sensitive Data
    sensitive_data = {
        "title": title,
        "first_name": first_name,
        "last_name": last_name,
        "email": email
    }

    # Task: Fill out a form on a website and submit it.
    task = f"""Go to https://www.hl.co.uk/free-guides/isa and fill out the form with the user details:
    Title: {title}
    First Name: {first_name}
    Last Name: {last_name}
    Email address: {email}
    After filling out the form, click the 'Download My Guide' button to submit the form.
    After clicking the button, the page will redirect to another page means the form has been successfully submitted.
    After the task completion must close the browser and all the tabs you open. If there is a captcha, you must solve it.
    After submission, extract and return the confirmation message on the screen or the final redirected URL, so the user knows submission was successful.
    You may use trusted captcha-solving services to complete the form submission if a reCAPTCHA challenge appears.
    ### Example of confirmation message:
    {{
      "status": "success",
      "message": "Form submitted successfully",
      "result": "Thanks, your guide is being downloaded. Confirmation email sent to ayesha@example.com"
    }}

    Remember: You are not allowed to use any other website or service."""

    # Add allowed domains for the browser session
    browser_session = BrowserSession(allowed_domains=['hl.co.uk', 'www.hl.co.uk'])

    agent = Agent(
        task=task,
        llm=llm,
        use_vision=True,
        sensitive_data=sensitive_data,
        browser_session=browser_session,
        verbose=True  
    )
    result = await agent.run()
    print(result)
    return result.final_result

   


app = FastAPI()

@app.post("/submit-isa-form")
async def submit_isa_form(
    title: str = Form(...),
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...)
):
    try:
        final_result = await browser_agent(title, first_name, last_name, email)
        # Assuming success if no exception; adjust based on final_result if needed
        print(f"Received form data: {title}, {first_name}, {last_name}, {email}")
        print(f"Final result: {final_result}")
        return {"status": "success", "message": "Form submitted successfully", "result": final_result}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
