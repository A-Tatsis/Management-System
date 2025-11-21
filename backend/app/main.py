from fastapi.responses import StreamingResponse
from fastapi import FastAPI, UploadFile, File, Body
from typing import List
import uuid
import pandas as pd
from .database import SessionLocal, engine, Base
from .models import Record
from .extraction import extract_fields
from fastapi.middleware.cors import CORSMiddleware
import io


EXPORT_COLUMNS = [
    "Type",
    "Source",
    "Date",
    "Client_Name",
    "Email",
    "Phone",
    "Company",
    "Service_Interest",
    "Amount",
    "VAT",
    "Total_Amount",
    "Invoice_Number",
    "Priority",
    "Message"
]

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Allow frontend at localhost:3000
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # Allow these origins
    allow_credentials=True,
    allow_methods=["*"],         # Allow GET, POST, PATCH, etc
    allow_headers=["*"],         # Allow all headers
)


# ----------------------------
# Upload & Extract Multi Files
# ----------------------------
@app.post("/import/{type_name}")
async def import_files(type_name: str, files: List[UploadFile] = File(...)):
    if type_name.upper() not in ["FORM", "EMAIL", "INVOICE"]:
        return {"error": "Invalid type. Use FORM, EMAIL, INVOICE"}

    db = SessionLocal()
    stored = 0

    for file in files:
        content = await file.read()
        text = content.decode("utf-8", errors="ignore")

        data = extract_fields(text, file.filename, type_name)

        record = Record(
            id=str(uuid.uuid4()),
            **data,
            status="pending",
            approved=False
        )

        db.add(record)
        stored += 1

    db.commit()
    db.close()

    return {"stored": stored}
    

@app.get("/records")
def get_all_records():
    db = SessionLocal()
    rows = db.query(Record).all()

    results = [
        {col.name: getattr(row, col.name) for col in row.__table__.columns}
        for row in rows
    ]

    db.close()
    return results

@app.get("/download/approved_excel")
def download_approved_excel():
    db = SessionLocal()
    records = db.query(Record).filter(Record.status == "approved").all()
    db.close()

    # Convert records to list of dicts with only the selected columns
    data = [{col: getattr(r, col) for col in EXPORT_COLUMNS} for r in records]

    # Create a Pandas DataFrame
    df = pd.DataFrame(data)

    # Save to Excel in-memory
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Approved Records")
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=approved_records.xlsx"}
    )

@app.get("/pending_records")
def get_pending_records():
    db = SessionLocal()
    rows = db.query(Record).filter(Record.status=="pending").all()
    results = [
        {col.name: getattr(row, col.name) for col in row.__table__.columns}
        for row in rows
    ]
    db.close()
    return results

@app.get("/approved_records")
def get_pending_records():
    db = SessionLocal()
    rows = db.query(Record).filter(Record.status=="approved").all()
    results = [
        {col.name: getattr(row, col.name) for col in row.__table__.columns}
        for row in rows
    ]
    db.close()
    return results

@app.patch("/edit_record/{record_id}")
def edit_record(record_id: str, updates: dict = Body(...)):
    db = SessionLocal()
    record = db.query(Record).get(record_id)
    if not record:
        db.close()
        return {"error": "Record not found"}

    if record.approved:
        db.close()
        return {"error": "Cannot edit an approved record"}

    for key, value in updates.items():
        if hasattr(record, key):
            setattr(record, key, value)
    
    db.commit()
    db.close()
    return {"message": "Record updated"}

@app.post("/approve_record/{record_id}")
def approve_record(record_id: str):
    db = SessionLocal()
    record = db.query(Record).get(record_id)
    if not record:
        db.close()
        return {"error": "Record not found"}
    
    record.status = "approved"
    record.approved = True
    db.commit()
    db.close()
    return {"message": "Record approved and added to main table"}

@app.post("/reject_record/{record_id}")
def reject_record(record_id: str):
    db = SessionLocal()
    record = db.query(Record).get(record_id)
    if not record:
        db.close()
        return {"error": "Record not found"}
    
    record.status = "rejected"
    db.commit()
    db.close()
    return {"message": f"Record rejected successful"}

