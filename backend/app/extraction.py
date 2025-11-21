import json
import os
from openai import OpenAI
from dotenv import load_dotenv
import re
from dateutil import parser as date_parser 

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

FIELDS = [
    "Type", "Source", "Date", "Client_Name", "Email", "Phone", "Company",
    "Service_Interest", "Amount", "VAT", "Total_Amount",
    "Invoice_Number", "Priority", "Message"
]

def empty_record(type_name: str, source: str):
    """Return a blank structured dictionary."""
    return {field: "" for field in FIELDS} | {
        "Type": type_name.upper(),
        "Source": source
    }

def extract_fields(text: str, file_name: str, type_name: str):
    """
    Extract fields using OpenAI structured JSON extraction.
    """

    system_prompt = """
    You are an expert data extraction model.

    Extract ONLY the following fields from the provided text and return **strict JSON**:

    - Type
    - Source
    - Date
    - Client_Name
    - Email
    - Phone
    - Company
    - Service_Interest
    - Amount
    - VAT
    - Total_Amount
    - Invoice_Number
    - Priority
    - Message

    Use empty strings "" if a value is missing.
    Never invent data. Only extract what exists.
    FORMAT: return only a JSON object.
    """

    user_prompt = f"""
    File Name: {file_name}
    Type: {type_name.upper()}

    Text Content:
    ----------------
    {text}
    ----------------

    Extract the values.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0
        )
        raw = response.choices[0].message.content.strip()

        raw = re.sub(r"^```json\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"```$", "", raw)

        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            print("OpenAI Extraction Error:", e)
            data = {}

        cleaned = empty_record(type_name, file_name)
        cleaned.update({field: data.get(field, "") for field in FIELDS})

        raw_date = cleaned.get("Date", "")
        if raw_date:
            try:
                dt = date_parser.parse(raw_date, dayfirst=True)
                cleaned["Date"] = dt.strftime("%d/%m/%Y")
            except (ValueError, OverflowError) as e:
                print("Date parsing error:", e)

        return cleaned

    except Exception as e:
        print("OpenAI Extraction Error:", e)

        # fallback — return minimal result
        fallback = empty_record(type_name, file_name)
        fallback["Message"] = text
        return fallback
