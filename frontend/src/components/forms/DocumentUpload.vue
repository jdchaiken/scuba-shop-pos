<!-- frontend/src/components/forms/DocumentUpload.vue -->
<template>
    <form @submit.prevent="uploadDocument">
        <div>
            <label for="type">Document Type:</label>
            <select v-model="document.type" id="type" required>
                <option v-for="type in types" :key="type.id" :value="type.id">
                    {{ type.name }}
                </option>
            </select>
        </div>
        <div>
            <label for="document">Select File:</label>
            <input type="file" @change="onFileChange" id="document" required />
        </div>
        <button type="submit">Upload Document</button>
    </form>
    <p v-if="message">{{ message }}</p>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../../services/sync';

export default {
    data() {
        return {
            types: [],
            document: {
                type: null,
                file: null,
            },
            message: '',
        };
    },
    async created() {
        try {
            const res = await axios.get('http://localhost:8000/api/document-types/');
            this.types = res.data;
        } catch (error) {
            console.error('Error fetching document types:', error);
        }
    },
    methods: {
        onFileChange(e) {
            this.document.file = e.target.files[0];
        },
        async uploadDocument() {
            if (!this.document.file) {
                this.message = 'Please select a file.';
                return;
            }

            const formData = new FormData();
            formData.append('type', this.document.type);
            formData.append('document', this.document.file);

            try {
                await axios.post('http://localhost:8000/api/documents/', formData, {
                    headers: {
                        'Content-Type': 'multipart/form-data'
                    }
                });
                this.message = 'Document uploaded successfully.';
                this.resetForm();
            } catch (error) {
                if (!error.response) {
                    // Network error, save offline
                    await addOfflineAction({ type: 'document', payload: { type: this.document.type, file: this.document.file.name } });
                    this.message = 'Network error. Document saved offline and will sync when online.';
                    this.resetForm();
                } else {
                    console.error('Error uploading document:', error);
                    this.message = 'Failed to upload document.';
                }
            }
        },
        resetForm() {
            this.document = {
                type: null,
                file: null,
            };
        }
    }
};
</script>

<style scoped>
form {
    display: flex;
    flex-direction: column;
}

div {
    margin-bottom: 10px;
}

label {
    margin-bottom: 5px;
}

input,
select {
    padding: 5px;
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
    margin-top: 10px;
    color: green;
}
</style>