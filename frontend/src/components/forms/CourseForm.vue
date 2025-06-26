<!-- frontend/src/components/forms/CourseForm.vue -->
<template>
    <form @submit.prevent="saveCourse">
        <div>
            <label for="title">Course Title:</label>
            <input v-model="course.title" id="title" required />
        </div>
        <div>
            <label for="description">Description:</label>
            <textarea v-model="course.description" id="description" required></textarea>
        </div>
        <div>
            <label for="price">Price ($):</label>
            <input v-model.number="course.price" id="price" type="number" min="0" step="0.01" required />
        </div>
        <div>
            <label for="start_date">Start Date:</label>
            <input v-model="course.start_date" id="start_date" type="date" required />
        </div>
        <div>
            <label for="end_date">End Date:</label>
            <input v-model="course.end_date" id="end_date" type="date" required />
        </div>
        <div>
            <label for="instructor">Instructor:</label>
            <input v-model="course.instructor" id="instructor" required />
        </div>
        <button type="submit">Save Course</button>
    </form>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../../services/sync';

export default {
    data() {
        return {
            course: {
                title: '',
                description: '',
                price: 0.00,
                start_date: '',
                end_date: '',
                instructor: '',
            },
        };
    },
    methods: {
        async saveCourse() {
            try {
                await axios.post('http://localhost:8000/api/courses/', this.course);
                alert('Course saved successfully.');
                this.resetForm();
            } catch (error) {
                if (!error.response) {
                    // Network error, save offline
                    await addOfflineAction({ type: 'course', payload: this.course });
                    alert('Network error. Course saved offline and will sync when online.');
                    this.resetForm();
                } else {
                    console.error('Error saving course:', error);
                    alert('Failed to save course.');
                }
            }
        },
        resetForm() {
            this.course = {
                title: '',
                description: '',
                price: 0.00,
                start_date: '',
                end_date: '',
                instructor: '',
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
textarea {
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
</style>