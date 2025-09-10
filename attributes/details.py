from utils.google_sheets import get_sheets
from utils.hosting_webmail import send_email_util

sheets=get_sheets()

def get_client_info():
    sheet = sheets.get_worksheet(0)
    sh=sheet.get_all_values()
    data=[]
    for row in sh[1:]:
        if len(row) >= 3 and row[3]=="":
            data.append({
                "Name": row[0],
                "Email": row[1],
                "Company": row[2]
            })
    return data

    
def send_email_(email:str,subject:str,message:str):
    send_email_util(email,subject,message)
    sheet=sheets.get_worksheet(0)
    cell=sheet.find(email)
    row=cell.row
    sheet.update_cell(row,4,"Sent")
    
