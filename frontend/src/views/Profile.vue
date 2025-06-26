<!-- frontend/src/views/Profile.vue -->
<template>
    <div>
        <h1>Your Profile</h1>
        <p>Name: {{ user.first_name }} {{ user.last_name }}</p>
        <p>Email: {{ user.email }}</p>
        <p>Age: {{ user.age }}</p>
        <p>Waivers Valid: {{ user.waivers_valid ? 'Yes' : 'No' }}</p>

        <h2>Upload Documents</h2>
        <DocumentUpload />
    </div>
</template>

<script>
import { useAuthStore } from '../store/auth';
import DocumentUpload from '../components/forms/DocumentUpload.vue';

export default {
    components: { DocumentUpload },
    computed: {
        user() {
            const auth = useAuthStore();
            return auth.user || {};
        }
    }
};
</script>

<style scoped>
h1,
h2 {
    text-align: center;
}

p {
    text-align: center;
    font-size: 1.1em;
}
</style>