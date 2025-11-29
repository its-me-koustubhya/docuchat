import { useState, useEffect } from "react";
import { documentsAPI } from "../services/api";

function Sidebar({ onDocumentSelect }) {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedDoc, setSelectedDoc] = useState(null);

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const docs = await documentsAPI.list();
      setDocuments(docs);
    } catch (error) {
      console.error("Failed to fetch documents:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  const handleDelete = async (docId, filename) => {
    if (!confirm(`Delete "${filename}"?`)) return;

    try {
      await documentsAPI.delete(docId);
      setDocuments((docs) => docs.filter((d) => d.id !== docId));
      if (selectedDoc === docId) {
        setSelectedDoc(null);
      }
    } catch (error) {
      alert(
        `Failed to delete: ${error.response?.data?.detail || error.message}`
      );
    }
  };

  const handleSelect = (docId) => {
    setSelectedDoc(docId);
    if (onDocumentSelect) {
      onDocumentSelect(docId);
    }
  };

  if (loading) {
    return (
      <div className="w-64 bg-white border-r p-4">
        <p className="text-gray-500">Loading documents...</p>
      </div>
    );
  }

  return (
    <div className="w-64 bg-white border-r flex flex-col h-full">
      {/* Header */}
      <div className="p-4 border-b">
        <h2 className="text-lg font-bold text-gray-800">My Documents</h2>
        <p className="text-sm text-gray-500">{documents.length} files</p>
      </div>

      {/* Document List */}
      <div className="flex-1 overflow-y-auto p-2">
        {documents.length === 0 ? (
          <div className="text-center py-8 text-gray-500">
            <p className="text-4xl mb-2">📁</p>
            <p className="text-sm">No documents yet</p>
            <p className="text-xs">Upload one to get started!</p>
          </div>
        ) : (
          <div className="space-y-2">
            {documents.map((doc) => (
              <div
                key={doc.id}
                className={`p-3 rounded-lg cursor-pointer transition ${
                  selectedDoc === doc.id
                    ? "bg-blue-50 border-2 border-blue-500"
                    : "bg-gray-50 hover:bg-gray-100 border-2 border-transparent"
                }`}
                onClick={() => handleSelect(doc.id)}
              >
                {/* Filename */}
                <div className="flex items-start justify-between">
                  <div className="flex-1 min-w-0">
                    <p className="font-semibold text-sm text-gray-800 truncate">
                      📄 {doc.filename}
                    </p>
                    <p className="text-xs text-gray-500 mt-1">
                      {doc.chunk_count} chunks
                    </p>
                    <p className="text-xs text-gray-400">
                      {new Date(doc.uploaded_at).toLocaleDateString()}
                    </p>
                  </div>

                  {/* Delete Button */}
                  <button
                    onClick={(e) => {
                      e.stopPropagation();
                      handleDelete(doc.id, doc.filename);
                    }}
                    className="ml-2 text-red-500 hover:text-red-700 text-sm"
                    title="Delete document"
                  >
                    🗑️
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Sidebar;
