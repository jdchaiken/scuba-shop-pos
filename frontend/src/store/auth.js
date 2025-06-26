// frontend/src/store/auth.js
import { defineStore } from "pinia";
import axios from "axios";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    user: null,
    token: null,
  }),
  getters: {
    isLoggedIn: (state) => !!state.user,
    role: (state) => (state.user?.is_staff ? "staff" : "diver"),
  },
  actions: {
    async login(email, password) {
      try {
        const res = await axios.post("http://localhost:8000/api/token/", { email, password });
        this.token = res.data.access;
        axios.defaults.headers.common["Authorization"] = `Bearer ${this.token}`;
        const profile = await axios.get("http://localhost:8000/api/users/me/");
        this.user = profile.data;
      } catch (error) {
        console.error("Login failed:", error);
      }
    },
    logout() {
      this.user = null;
      this.token = null;
      delete axios.defaults.headers.common["Authorization"];
    },
    async fetchProfile() {
      if (this.token) {
        try {
          axios.defaults.headers.common["Authorization"] = `Bearer ${this.token}`;
          const profile = await axios.get("http://localhost:8000/api/users/me/");
          this.user = profile.data;
        } catch (error) {
          console.error("Fetching profile failed:", error);
        }
      }
    },
  },
});
