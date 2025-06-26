<!-- frontend/src/views/CourseList.vue -->
<template>
    <div>
        <h1>Available Courses</h1>
        <ul>
            <li v-for="course in courses" :key="course.id">
                <h3>{{ course.title }}</h3>
                <p>{{ course.description }}</p>
                <p>Instructor: {{ course.instructor }}</p>
                <p>Price: ${{ course.price }}</p>
                <button @click="enrollCourse(course.id)">Enroll</button>
            </li>
        </ul>
    </div>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../services/sync.js';

export default {
    data() {
        return {
            courses: [],
        };
    },
    async created() {
        try {
            const res = await axios.get('http://localhost:8000/api/courses/');
            this.courses = res.data;
        } catch (error) {
            console.error('Error fetching courses:', error);
        }
    },
    methods: {
        async enrollCourse(courseId) {
            try {
                await axios.post('http://localhost:8000/api/enrollments/', { course: courseId });
                alert('Enrolled in course successfully.');
            } catch (error) {
                if (!error.response) {
                    // Network error, save offline
                    await addOfflineAction({ type: 'course-enrollment', payload: { course: courseId, user: 1 } }); // Replace '1' with actual user ID if available
                    alert('Network error. Course enrollment saved offline and will sync when online.');
                } else {
                    console.error('Error enrolling in course:', error);
                    alert('Failed to enroll in course.');
                }
            }
        }
    }
};
</script>

<style scoped>
h1 {
    text-align: center;
    margin-bottom: 20px;
}

ul {
    list-style: none;
    padding: 0;
}

li {
    border: 1px solid #ccc;
    padding: 15px;
    margin-bottom: 10px;
}

button {
    padding: 10px;
    background-color: #17a2b8;
    color: white;
    border: none;
    cursor: pointer;
}

button:hover {
    background-color: #138496;
}
</style>