import frappe
import requests
import os

def download_attachments():
    live_url = "https://apcv14.etoserp.com"
    usr = "malikshahzada48@gmail.com"
    pwd = "328@328"
    
    # Files ka destination path
    dest_dir = frappe.get_site_path("public", "files")
    
    session = requests.Session()
    session.post(f"{live_url}/api/method/login", data={"usr": usr, "pwd": pwd})
    
    # Files ki list fetch karein
    files = frappe.get_all("File", fields=["file_name", "file_url", "name"])
    
    for f in files:
        if f.file_url and f.file_url.startswith("/files/"):
            save_path = os.path.join(dest_dir, f.file_name)
            
            # Agar file local pehle se nahi hai toh download karein
            if not os.path.exists(save_path):
                response = session.get(f"{live_url}{f.file_url}")
                if response.status_code == 200:
                    with open(save_path, "wb") as file:
                        file.write(response.content)
                    print(f"Downloaded: {f.file_name}")