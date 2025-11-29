import { useState, useRef } from "react";
import { documentsAPI } from "../services/api";

function UploadButton({ onUploadSuccess }) {
  const [uploading, setUploading] = useState(false);
  const [progress, setProgress] = useState(0);
  const fileInputRef = useRef(null);

  const handleFileSelect = async (e) => {
    const files = Array.from(e.target.files);
    if (files.length === 0) return;

    setUploading(true);

    let successCount = 0;
    let failCount = 0;
    const results = [];

    for (let i = 0; i < files.length; i++) {
      const file = files[i];

      try {
        console.log(`Uploading ${i + 1}/${files.length}: ${file.name}`);

        const result = await documentsAPI.upload(file, (percent) => {
          // Show progress for current file
          setProgress(percent);
        });

        successCount++;
        results.push(result);

        if (onUploadSuccess) {
          onUploadSuccess(result);
        }
      } catch (error) {
        failCount++;
        const errorMsg = error.response?.data?.detail || error.message;
        console.error(`Failed to upload ${file.name}:`, errorMsg);
      }
    }

    // Show summary
    const summary = `✅ Uploaded ${successCount} document(s) successfully!${
      failCount > 0 ? `\n❌ ${failCount} failed.` : ""
    }`;

    alert(summary);

    // Reset
    setProgress(0);
    setUploading(false);
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  return (
    <div>
      <input
        ref={fileInputRef}
        type="file"
        accept=".pdf,.txt,.docx"
        onChange={handleFileSelect}
        multiple
        className="hidden"
        id="file-upload"
      />

      <label
        htmlFor="file-upload"
        className={`flex items-center space-x-2 px-4 py-2 rounded-lg cursor-pointer transition ${
          uploading
            ? "bg-gray-300 cursor-not-allowed"
            : "bg-green-600 hover:bg-green-700 text-white"
        }`}
      >
        <span>📤</span>
        <span className="font-semibold">
          {uploading ? `Uploading... ${progress}%` : "Upload Document(s)"}
        </span>
      </label>
    </div>
  );
}

export default UploadButton;
