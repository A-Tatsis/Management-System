import React, { useState } from "react";
import { API } from "./api";
import EditModal from "./EditModal";

export default function Table({ data, type, reload }) {
  const [editRecord, setEditRecord] = useState(null);

  const approve = async (id) => {
    await API.post(`/approve_record/${id}`);
    reload();
  };

  const reject = async (id) => {
    await API.post(`/reject_record/${id}`, { reason: "User Rejected" });
    reload();
  };

  // Define fields you want to ignore in the table
  const ignoredFields = ["id", "approved"]; // add other fields to skip if needed

  // Generate headers dynamically, skipping ignored fields
  const headers =
    data.length > 0
      ? Object.keys(data[0]).filter((k) => !ignoredFields.includes(k))
      : [];

  if (type === "pending") headers.push("Actions"); // Only add for pending rows

  return (
    <div className="overflow-x-auto bg-white shadow rounded-lg p-4">
      <table className="min-w-full border border-gray-200 rounded-lg">
        <thead className="bg-gray-100">
          <tr>
            {headers.map((h) => (
              <th
                key={h}
                className="p-2 border text-sm font-semibold text-gray-700"
              >
                {h}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.map((r) => (
            <tr key={r.id} className="odd:bg-white even:bg-gray-50">
              {Object.keys(r)
                .filter((f) => !ignoredFields.includes(f))
                .map((field) => (
                  <td key={field} className="p-2 border text-sm">
                    {r[field]}
                  </td>
                ))}

              {type === "pending" && (
                <td className="p-2 border space-x-2">
                  <button
                    onClick={() => setEditRecord(r)}
                    className="px-3 py-1 text-xs bg-blue-500 text-white rounded hover:bg-blue-600"
                  >
                    Edit
                  </button>
                  <button
                    onClick={() => approve(r.id)}
                    className="px-3 py-1 text-xs bg-green-500 text-white rounded hover:bg-green-600"
                  >
                    Approve
                  </button>
                  <button
                    onClick={() => reject(r.id)}
                    className="px-3 py-1 text-xs bg-red-500 text-white rounded hover:bg-red-600"
                  >
                    Reject
                  </button>
                </td>
              )}
            </tr>
          ))}
        </tbody>
      </table>

      {editRecord && (
        <EditModal
          record={editRecord}
          onClose={() => {
            setEditRecord(null);
            reload();
          }}
        />
      )}
    </div>
  );
}
