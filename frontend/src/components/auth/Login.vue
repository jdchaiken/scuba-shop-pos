<!-- frontend/src/components/auth/Login.vue -->
<template>
    <div>
        <h2>Login</h2>
        <form @submit.prevent="login">
            <div>
                <label for="email">Email:</label>
                <input v-model="email" id="email" type="email" required />
            </div>
            <div>
                <label for="password">Password:</label>
                <input v-model="password" id="password" type="password" required />
            </div>
            <button type="submit">Login</button>
        </form>
        <p v-if="error">{{ error }}</p>
    </div>
</template>

<script>
import { useAuthStore } from '../../store/auth';
import { useRouter } from 'vue-router';

export default {
    data() {
        return {
            email: '',
            password: '',
            error: '',
        };
    },
    setup() {
        const auth = useAuthStore();
        const router = useRouter();
        return { auth, router };
    },
    methods: {
        async login() {
            try {
                await this.auth.login(this.email, this.password);
                if (this.auth.isLoggedIn) {
                    this.router.push({ name: 'Home' });
                } else {
                    this.error = 'Invalid credentials.';
                }
            } catch (err) {
                this.error = 'Login failed.';
                console.error(err);
            }
        }
    }
};
</script>

<style scoped>
div {
    max-width: 400px;
    margin: auto;
}

form {
    display: flex;
    flex-direction: column;
}

div>div {
    margin-bottom: 10px;
}

label {
    margin-bottom: 5px;
}

input {
    padding: 8px;
    font-size: 1em;
}

button {
    padding: 10px;
    font-size: 1em;
    background-color: #0077cc;
    color: white;
    border: none;
    cursor: pointer;
}

button:hover {
    background-color: #005fa3;
}

p {
    color: red;
}
</style>