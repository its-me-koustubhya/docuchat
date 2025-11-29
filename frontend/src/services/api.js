import axios from "axios";

const API_BASE_URL = "http://localhost:8000";

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Add token to requests automatically
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle errors globally
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem("token");
      window.location.href = "/";
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  // mockLogin: async (email, name) => {
  //   const response = await api.post("/auth/google", {
  //     email,
  //     name,
  //     google_id: `mock_${Date.now()}`,
  //   });
  //   return response.data;
  // },
  googleLogin: async (googleToken) => {
    const response = await api.post("/auth/google", {
      token: googleToken, // Send Google ID token
    });
    return response.data;
  },

  getMe: async () => {
    const response = await api.get("/auth/me");
    return response.data;
  },
};

// Documents API
export const documentsAPI = {
  upload: async (file, onProgress) => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await api.post("/documents/upload", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
      onUploadProgress: (progressEvent) => {
        const percentCompleted = Math.round(
          (progressEvent.loaded * 100) / progressEvent.total
        );
        if (onProgress) onProgress(percentCompleted);
      },
    });
    return response.data;
  },
  list: async () => {
    const response = await api.get("/documents");
    return response.data;
  },

  delete: async (documentId) => {
    const response = await api.delete(`/documents/${documentId}`);
    return response.data;
  },
};

// Chat API
export const chatAPI = {
  ask: async (question) => {
    const response = await api.post("/documents/chat", { question });
    return response.data;
  },
};

export default api;
