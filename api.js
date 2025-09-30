import axios from "axios";

const API_BASE_URL = "https://api.talentum.network/v1";
let authToken = null;

export const setAuthToken = (token) => {
  authToken = token;
};

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: { "Content-Type": "application/json" },
});

api.interceptors.request.use((config) => {
  if (authToken) config.headers.Authorization = `Bearer ${authToken}`;
  return config;
});

export const login = async (email, password) => {
  const res = await api.post("/auth/login", { email, password });
  setAuthToken(res.data.token);
  return res.data;
};

export const getServices = async () => {
  const res = await api.get("/services");
  return res.data;
};

export default api;
