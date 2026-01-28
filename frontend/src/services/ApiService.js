import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

// Change this to your backend URL
const API_BASE_URL = 'http://localhost:5000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests automatically
api.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('userToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// API Service - No business logic, just API calls
const ApiService = {
  // Auth endpoints
  signup: async (name, email, password) => {
    const response = await api.post('/auth/signup', { name, email, password });
    return response.data;
  },

  login: async (email, password) => {
    const response = await api.post('/auth/login', { email, password });
    return response.data;
  },

  getProfile: async () => {
    const response = await api.get('/auth/me');
    return response.data;
  },

  logout: async () => {
    const response = await api.post('/auth/logout');
    return response.data;
  },

  // Video endpoints
  getDashboard: async () => {
    const response = await api.get('/dashboard');
    return response.data;
  },

  getVideoStream: async (videoId, playbackToken = null) => {
    const url = playbackToken 
      ? `/video/${videoId}/stream?token=${playbackToken}`
      : `/video/${videoId}/stream`;
    const response = await api.get(url);
    return response.data;
  },
};

export default ApiService;
