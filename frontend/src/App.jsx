import React from "react";
import { useState, useEffect } from "react";
import UploadForm from "./UploadForm";
import Tabs from "./Tabs";

export default function App() {
  const [activeTab, setActiveTab] = useState("pending");

  return (
    <div style={{ padding: 20 }}>
      <h1 className="text-3xl md:text-4xl font-extrabold">Record Management System</h1>

      <UploadForm />

      <div style={{ marginTop: 30 }}>
        <Tabs activeTab={activeTab} setActiveTab={setActiveTab} />
      </div>
    </div>
  );
}
