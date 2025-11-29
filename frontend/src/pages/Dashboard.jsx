import { useEffect, useState } from "react";
import { authAPI } from "../services/api";
import { getUser, logout } from "../utils/auth";
import ChatInterface from "../components/ChatInterface";
import UploadButton from "../components/UploadButton";
import Sidebar from "../components/Sidebar";

function Dashboard() {
  const [user, setUser] = useState(getUser());
  const [selectedDocument, setSelectedDocument] = useState(null);
  const [refreshSidebar, setRefreshSidebar] = useState(0);

  useEffect(() => {
    const verifyAuth = async () => {
      try {
        const userData = await authAPI.getMe();
        setUser(userData);
      } catch (error) {
        console.error("Auth verification failed:", error);
        logout();
      }
    };
    verifyAuth();
  }, []);

  const handleUploadSuccess = (document) => {
    console.log(`✅ Uploaded: ${document.filename}`);
    // Trigger sidebar refresh
    setRefreshSidebar((prev) => prev + 1);
  };

  return (
    <div className="h-screen flex flex-col bg-gray-50">
      {/* Top Bar */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">DocuChat 📚</h1>

          <div className="flex items-center space-x-4">
            <UploadButton onUploadSuccess={handleUploadSuccess} />

            <span className="text-gray-600">{user?.name}</span>

            <button
              onClick={logout}
              className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition"
            >
              Logout
            </button>
          </div>
        </div>
      </div>

      {/* Main Content - Sidebar + Chat */}
      <div className="flex-1 flex overflow-hidden">
        {/* Sidebar */}
        <Sidebar
          key={refreshSidebar} // Force refresh when new doc uploaded
          onDocumentSelect={setSelectedDocument}
        />

        {/* Chat Interface */}
        <div className="flex-1 max-w-4xl mx-auto w-full">
          <ChatInterface selectedDocument={selectedDocument} />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
