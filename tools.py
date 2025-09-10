from langchain_core.tools import tool
from attributes.details import get_client_info,send_email_

@tool
def get_client_details():
    "This tool retrieves clients details from a spreadsheet. Sends this to the chatbot so that it can formulate an email."
    print("get_client_details called")
    data=get_client_info()
    return data

@tool
def send_email_bulk(clients:list,subject:str, message:str):
    "This tool fetches clients list, sends an email to cliens after fetching records from google sheets."
    print("send_email_bulk called")
    if clients==[]:
        return "No more clients to send emails to."
    for client in clients:
        name = client["Name"]
        email = client["Email"]
        company = client["Company"]
        sub_ = subject.format(Name=name, Company=company)
        mess_ = message.format(Name=name, Company=company)

        send_email_(email,sub_,mess_)
    return f"Emails sent successfully to {len(clients)} clients."


tool=[get_client_details,
      send_email_bulk]