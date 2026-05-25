import os 
import json 
import sys 
import re 
import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow 
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.auth.transport.requests import Request
from openai import OpenAI
import openai 

# Set up OpenAI API Key
openai_api_key = 'ENTER_API_KEY'
os.environ[ 'OPENAI_API_KEY'] = openai_api_key

# If modifying these SCOPES, delete the file token,json.
SCOPES = ['https://www.googleapls.com/auth/gma11.readonly']

def authenticate_gmail():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds. refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'path_to_your_client_secret.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json','w') as token:
            token.write(creds.to_json())

    service = build('gmail', 'vl', credentials=creds)
    return service

def list_messages(service, max_result):
    if len(sys.argv) › 1:
        results = service.users().messages().list(userId='me', maxResults=max_result, q=sys.argv[1]) .execute()
    else:
        results = service.users().messages().list(userId='me', maxRsults=max_result) .execute()
    return results.get ('messages', [])

def get_message(service, msg_id):
    message = service.users().messages().get(userId='me', id=msg_id).execute()
    return message['snippet']

def sunmarize_text(text):
    client = OpenAI()
    response = client.chat.completions.create(
    messages=[{"role": "user", "content": f"Summarize the following email:{text}"}],
    model="gpt -4.1-nano", 
    temperature=1
    )
    return response.choices[0].message.content

def get_header(headers, name): 
    for header in headers:
        if header['name'] == name:
            return header['value']
    return None

def convert_to_readable_date(timestamp_ms):
    timestamp = int(timestamp_ms) / 1000
    return datetime.datetime.fromtimestamp(timestamp).strftime('$Y-%m-%d %H:%M:%S')


def main():
    gmail_service = authenticate_gmail()
    if len(sys.argv) > 2:
        messages = list_messages(gmail_service, sys.argv[2])
    else:
        messages = list_messages(gmail_service, 5)


    if not messages:
        print('No messages found.')
        return

    json_emails = []

    print( 'Summarized Emails:')

    for message in messages:
        email = {}
        msg = gmail_service.users().messages().get(userId='me', id=message['id']).execute()
        received_timestamp_ms = msg.get('internalDate')

        headers = msg['payload']['headers']
        subject = get_header(headers,'Subject')
        sender = get_header(headers, 'From' )
        
        received_timestamp_ms = msg.get('internalDate')
        received_timestamp = convert_to_readable_date(received_timestamp_ms)
        
        msg_snippet = msg[ 'snippet']
        summary = summarize_text(msg_snippet)
        email["original"] = msg_snippet
        email["summary"]= summary
        email['sender'] = sender
        email['subject'] = subject
        email['timestamp'] = received_timestamp
        json_emails.append (email)
        
    return json_emails
        
if __name__ == '__main__':
        emails = main()
        #print (emails)
        print(json.dumps(emails))
