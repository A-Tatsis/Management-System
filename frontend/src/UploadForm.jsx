import React, { useState } from "react";
import { API } from "./api";

export default function UploadForm() {
  const [files, setFiles] = useState([]);
  const [type, setType] = useState("FORM"); // default type

  const sendFiles = async () => {
    if (files.length === 0) return alert("Select files first");

    const form = new FormData();
    files.forEach(f => form.append("files", f));

    try {
      await API.post(`/import/${type}`, form);
      alert(`Uploaded ${type} files for review!`);
      setFiles([]); // clear after upload
    } catch (err) {
      console.error(err);
      alert("Upload failed!");
    }
  };

  return (
    <div className="bg-white shadow rounded-lg p-4 mb-6">
      <h3 className="text-lg font-bold mb-3">Import New Data</h3>

      <label className="block mb-2">
        Select Type:
        <select
          className="ml-2 border rounded p-2"
          value={type}
          onChange={(e) => setType(e.target.value)}
        >
          <option value="FORM">FORM</option>
          <option value="EMAIL">EMAIL</option>
          <option value="INVOICE">INVOICE</option>
        </select>
      </label>

      <input
        type="file"
        multiple
        onChange={(e) => setFiles([...e.target.files])}
        className="border p-2 rounded"
      />

      <button
        onClick={sendFiles}
        className="mt-4 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      >
        Upload
      </button>
    </div>
  );
}
