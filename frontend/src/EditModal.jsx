import React, { useState } from "react";
import { API } from "./api";

const EDITABLE_FIELDS = [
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
];

export default function EditModal({ record, onClose }) {
  const [data, setData] = useState(record);

  const save = async () => {
    try {
      await API.patch(`/edit_record/${record.id}`, data);
      onClose();
    } catch (err) {
      console.error(err);
      alert("Failed to save record.");
    }
  };

  return (
    <div className="fixed inset-0 bg-black/50 flex items-start justify-center pt-10 z-50">
      <div className="bg-white rounded-lg shadow-lg p-6 w-96 max-h-[80vh] overflow-y-auto">
        <h3 className="text-lg font-bold mb-4">Edit Record</h3>

        {EDITABLE_FIELDS.map((field) => (
          <div key={field} className="mb-3">
            <label className="font-medium">{field}</label>
            <input
              value={data[field] ?? ""}
              onChange={(e) => setData({ ...data, [field]: e.target.value })}
              className="w-full border rounded p-2 mt-1"
            />
          </div>
        ))}

        <div className="flex space-x-3 mt-4">
          <button
            onClick={save}
            className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
          >
            Save
          </button>

          <button
            onClick={onClose}
            className="px-4 py-2 bg-gray-400 text-white rounded hover:bg-gray-500"
          >
            Cancel
          </button>
        </div>
      </div>
    </div>
  );
}
