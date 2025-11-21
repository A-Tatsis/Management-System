import React, { useEffect, useState } from "react";
import { API } from "./api";
import Table from "./Table";
import { ArrowDownTrayIcon } from "@heroicons/react/24/solid";

export default function Tabs({ activeTab, setActiveTab }) {
  const [pending, setPending] = useState([]);
  const [approved, setApproved] = useState([]);

  const loadData = async () => {
    const all = await API.get("/records");
    setPending(all.data.filter(r => r.status === "pending"));
    setApproved(all.data.filter(r => r.approved === true));
  };

  useEffect(() => {
    loadData();
  }, []);

  const downloadExcel = async () => {
    try {
      const response = await API.get("/download/approved_excel", {
        responseType: "blob",
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement("a");
      link.href = url;
      link.setAttribute("download", "approved_records.xlsx");
      document.body.appendChild(link);
      link.click();
      link.parentNode.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (err) {
      console.error(err);
      alert("Failed to download Excel file.");
    }
  };

  return (
     <>
      <div className="flex items-center space-x-3 mb-4">
        <button
          onClick={downloadExcel}
          className="flex items-center px-4 py-2 bg-blue-600 text-white rounded hover:bg-purple-700"
        >
          <ArrowDownTrayIcon className="w-5 h-5 mr-2" />
          Download Approved Records
        </button>

        <button
          onClick={() => setActiveTab("pending")}
          className={`px-4 py-2 rounded ${activeTab === "pending" ? "bg-orange-600 text-white" : "bg-gray-200"}`}
        >
          Pending
        </button>

        <button
          onClick={() => setActiveTab("approved")}
          className={`px-4 py-2 rounded ${activeTab === "approved" ? "bg-green-600 text-white" : "bg-gray-200"}`}
        >
          Approved
        </button>
      </div>

      {activeTab === "pending" && <Table data={pending} type="pending" reload={loadData} />}
      {activeTab === "approved" && <Table data={approved} type="approved" reload={loadData} />}
    </>
  );
}
