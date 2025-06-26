<!-- frontend/src/App.vue -->
<template>
  <div id="app">
    <nav>
      <router-link to="/">Home</router-link>
      <router-link v-if="!isLoggedIn" to="/login">Login</router-link>
      <router-link v-if="isLoggedIn" to="/profile">Profile</router-link>
      <router-link v-if="isLoggedIn && role === 'staff'" to="/admin">Admin</router-link>
      <button v-if="isLoggedIn" @click="logout">Logout</button>
    </nav>
    <router-view />
  </div>
</template>

<script>
import { useAuthStore } from './store/auth';
import { computed } from 'vue';
import { useRouter } from 'vue-router';

export default {
  setup() {
    const auth = useAuthStore();
    const router = useRouter();
    const isLoggedIn = computed(() => auth.isLoggedIn);
    const role = computed(() => auth.role);

    const logout = () => {
      auth.logout();
      router.push({ name: 'Login' });
    };

    return { isLoggedIn, role, logout };
  }
};
</script>

<style>
nav {
  display: flex;
  justify-content: space-around;
  background-color: #0077cc;
  padding: 10px;
}

nav a {
  color: white;
  text-decoration: none;
  font-weight: bold;
}

nav button {
  padding: 5px 10px;
  background-color: #dc3545;
  color: white;
  border: none;
  cursor: pointer;
}

nav button:hover {
  background-color: #c82333;
}
</style>